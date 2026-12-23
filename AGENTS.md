# ovos-skill-ggwave

An OpenVoiceOS skill that turns the ggwave audio transformer plugin on and off by voice.
It also installs a persona on a bus message. It contains no audio code.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_skill_ggwave/__init__.py` | `GGWaveSkill`: all the code. |
| `ovos_skill_ggwave/locale/<lang>/` | Intent, entity and dialog files, and `skill.json`. |
| `ovos_skill_ggwave/version.py` | The version that `pyproject.toml` reads for the package. |
| `version.py` | The version file that the release workflows write. Do not edit either by hand. |
| `test/unittests/` | Handler tests on a `FakeBus`. |
| `test/end2end/` | ovoscope tests, golden and negative utterances for each language. |
| `docs/` | User and developer pages. `docs/check_examples.py` compares them with the source. |

## Test and lint

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/pytest test/            # .github/workflows/build-tests.yml and coverage.yml
.venv/bin/pytest test/end2end/    # .github/workflows/ovoscope.yml
uvx ruff check .                  # .github/workflows/lint.yml
python3 docs/check_examples.py    # docs against source, standard library only
```

The CI test jobs install the system packages `swig` and `libfann-dev`.

## Rules that tests and workflows enforce

- Each language folder with an intent file has `test/end2end/golden_utterances_<lang>.jsonl`.
- Each language folder ships all the intent files of `en-US`.
- A golden row names an intent file of its language.
- At least 85 % of the routing checks go right (`ovoscope_min_routing_rate` in `pyproject.toml`).
  A golden row checks that its utterance reaches its intent.
  A negative row checks that its utterance reaches no intent of this skill.
- A negative utterance file needs a golden file for the same language.
- The `en-US` folder must exist (`skill-check.yml`).
- `repo-health.yml` checks the version block markers of `version.py`.

The golden tests are in `test/end2end/test_golden_utterances.py`.

## Related code

The skill sends `ovos.ggwave.enable` and `ovos.ggwave.disable` to `ovos-audio-transformer-plugin-ggwave`.
Check the message names in that repository before you change one.
