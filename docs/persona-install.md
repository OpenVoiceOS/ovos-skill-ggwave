# Persona install
<!-- agent-hint
covers: the bus message that installs a persona, the store setting and the steps of the install
source: ovos_skill_ggwave/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: bus-messages.md
-->

This page shows how a bus message installs a persona for [ovos-persona](https://github.com/OpenVoiceOS/ovos-persona).
No voice command starts this install.

Send this message to install the first persona of the store:

```json
{"type": "ovos.persona.install.index", "data": {"index": 0}}
```

While the ggwave plugin listens, a `JSON:` audio code can carry such a message.

## Steps

1. The skill downloads the store file. Each line of the file is one persona in JSON.
2. `index` selects a line. The first line is 0. With no `index`, or an index out of range, the skill logs an error.
3. The persona must have a `name`. The skill writes the persona to `~/.config/ovos_persona/<name>.json`.
   It leaves out `description`, and it replaces a file of the same name.
4. For each entry of `solvers`, the skill sends `ovos.pip.install` with the entry as the package name.
   It skips `ovos-solver-failure-plugin`.
5. The skill speaks the `catch_phrase` of the persona.
   With no `catch_phrase`, it speaks "Persona <name> has been installed and is ready for use.", in English in each language.
6. The skill plays `snd/acknowledge.mp3`.

The skill does not wait for the package installs, so the answer does not show that they succeeded.
When the download fails, the skill logs the error and speaks nothing.

## Package installs

`ovos-core` handles `ovos.pip.install`.
It installs a package only when `mycroft.conf` allows it:

```json
{
  "skills": {
    "installer": {
      "allow_pip": true
    }
  }
}
```

`ovos-persona` reads this persona folder when it starts, unless its `personas_path` setting names a different folder.
To load the persona, restart OpenVoiceOS after the package installs finish.

## Store setting

| Key | Default | Effect |
| :--- | :--- | :--- |
| `persona_store_url` | `https://raw.githubusercontent.com/TigreGotico/ovos-persona-marketplace/master/personas.jsonl` | The address of the store file. |

The store decides which packages the installer receives.
Set `persona_store_url` only to a source that you trust.

---

[← Prev](bus-messages.md) · [Home](index.md)
