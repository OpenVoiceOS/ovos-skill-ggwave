#!/usr/bin/env python3
"""Compare the tables and patterns in the docs with the source. Standard library only."""
import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "ovos_skill_ggwave"
LOCALE = PKG / "locale"
PAGES = {p.name: p.read_text(encoding="utf-8") for p in [ROOT / "README.md", *(ROOT / "docs").glob("*.md")]}
errors = []
compared = 0


def check(ok, what):
    global compared
    compared += 1
    if not ok:
        errors.append(what)


def table(page, first, second):
    """Rows of the table of a page whose header starts with these two cells."""
    rows, inside = [], False
    for line in PAGES[page].splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
        if line.startswith("|") and cells[:2] == [first, second]:
            inside = True
        elif inside and line.startswith("|"):
            if not cells[0].startswith(":-"):
                rows.append(cells)
        elif inside:
            break
    check(bool(rows), f"{page}: no table '{first} | {second}'")
    return rows


def text(cell):
    return cell.strip('`"')


def lines(path):
    return [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.startswith("#")]


def expand(pattern):
    group = re.search(r"\(([^()\[\]]*)\)|\[([^()\[\]]*)\]", pattern)
    if not group:
        return {" ".join(pattern.split()).lower()}
    options = group[1].split("|") if group[1] is not None else ["", *group[2].split("|")]
    out = set()
    for option in options:
        out |= expand(pattern[:group.start()] + option + pattern[group.end():])
    return out


def sentences(lang, intent):
    patterns = lines(LOCALE / lang / f"{intent}_ggwave.intent")
    entity = LOCALE / lang / "ggwave.entity"
    if entity.is_file():
        patterns = [p.replace("{ggwave}", e) for p in patterns for e in lines(entity)]
    return set().union(*map(expand, patterns))


tree = ast.parse((PKG / "__init__.py").read_text(encoding="utf-8"))
calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)]
listened = {c.args[0].value for c in calls if c.func.attr == "add_event"}
sent = {c.args[0].value for c in calls if c.func.attr == "forward"}
sent |= {n.args[0].value for n in ast.walk(tree)
         if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "Message"}
timeout = next(n.value for n in tree.body if isinstance(n, ast.Assign) and n.targets[0].id == "TIMEOUT_SECONDS")
timeout = eval(compile(ast.Expression(timeout), "timeout", "eval"), {"__builtins__": {}})
prop = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "persona_store_url")
fallback = next(n for n in ast.walk(prop) if isinstance(n, ast.BoolOp))  # settings.get(key) or default
key, default = fallback.values[0].args[0].value, fallback.values[1].value

# settings tables
for page in ("README.md", "persona-install.md"):
    rows = table(page, "Key", "Default")
    check([(text(r[0]), text(r[1])) for r in rows] == [(key, default)], f"{page}: settings differ from source")

# bus message tables and the timer
rows = table("bus-messages.md", "Message", "What the skill does")
check({text(r[0]) for r in rows} == listened, f"received messages differ from {sorted(listened)}")
rows = table("bus-messages.md", "Message", "When")
check({text(r[0]) for r in rows} == sent, f"sent messages differ from {sorted(sent)}")
found = set(re.findall(r"(\d+) seconds", PAGES["bus-messages.md"]))
check(found == {str(timeout)}, f"timers {sorted(found)} differ from {timeout} seconds")
sounds = {n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and str(n.value).endswith(".mp3")}
check(set(re.findall(r"snd/\w+\.mp3", PAGES["bus-messages.md"])) == sounds, f"sounds differ from {sorted(sounds)}")

# skill id
entry = re.search(r'\[project\.entry-points\."opm\.skill"\]\n"([^"]+)"', (ROOT / "pyproject.toml").read_text())
check(f"skills/{entry[1]}/settings.json" in PAGES["README.md"], "settings path does not name the skill id")

# English answers and sentences
dialogs = {p.stem: lines(p) for p in (LOCALE / "en-US").glob("*.dialog")}
rows = table("voice-commands.md", "Dialog", "When the skill speaks it")
check({text(r[0]): [text(r[2])] for r in rows} == dialogs, "answer table differs from the en-US dialogs")
for said, ask, answer in table("README.md", "You say", "Asks for"):
    intent, dialog = {"on": ("enable", "ggwave_enabled"), "off": ("disable", "ggwave_already_disabled")}[ask]
    check(text(said).lower() in sentences("en-US", intent), f"README: {said} is not an en-US {intent} sentence")
    check([text(answer)] == dialogs[dialog], f"README: answer of {said} differs from {dialog}")
for intent in ("enable", "disable"):
    block = "\n".join(lines(LOCALE / "en-US" / f"{intent}_ggwave.intent"))
    check(f"```text\n{block}\n```" in PAGES["voice-commands.md"], f"en-US {intent} patterns differ")

# language table and the examples in the README
for lang, on, off in table("voice-commands.md", "Language", "Turn on"):
    if on == "not supported":
        check(off == on and not (LOCALE / lang).exists(), f"{lang}: it has a locale folder")
        continue
    check(text(on).lower() in sentences(lang, "enable"), f"{lang}: {on} is not an enable sentence")
    check(text(off).lower() in sentences(lang, "disable"), f"{lang}: {off} is not a disable sentence")
examples = re.findall(r'"([^"]+)" \(([a-z]{2}-[A-Z]{2})\)', PAGES["README.md"])
check(bool(examples), "README: no examples in other languages")
for said, lang in examples:
    check(said.lower() in sentences(lang, "enable"), f"README: {said} is not a {lang} enable sentence")

print(f"listened: {sorted(listened)}")
print(f"sent: {sorted(sent)}")
for error in errors:
    print("DIFF", error)
print(f"compared: {compared}, differences: {len(errors)}")
sys.exit(1 if errors else 0)
