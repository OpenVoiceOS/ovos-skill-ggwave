# GGWave Skill
<!-- agent-hint
covers: what the skill does, install, the ggwave plugin it needs, voice commands, limits and settings
source: ovos_skill_ggwave/__init__.py, ovos_skill_ggwave/locale/en-US/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill turns the ggwave listener on and off by voice.
[ggwave](https://github.com/ggerganov/ggwave) sends data as sound.
The [ggwave audio plugin](https://github.com/OpenVoiceOS/ovos-audio-transformer-plugin-ggwave) hears these audio codes.
The skill decodes no audio. It sends requests to the plugin on the message bus.
The skill also installs a persona when a [bus message](docs/persona-install.md) asks for it.

## Install

PyPI holds `ovos-skill-ggwave` releases up to 0.3.5a9. These releases are older than the code that these pages describe.
The releases 0.3.4 and 0.3.5a9 require `ovos-workshop` below 4.0.0.
Install the skill from a clone, in the environment that runs OpenVoiceOS:

```bash
git clone https://github.com/OpenVoiceOS/ovos-skill-ggwave
uv pip install --prerelease=allow ./ovos-skill-ggwave
```

`--prerelease=allow` is necessary because the skill requires a prerelease of `ovos-workshop`.

### The ggwave plugin

The skill needs the ggwave audio plugin in the listener.

```bash
uv pip install --prerelease=allow ovos-audio-transformer-plugin-ggwave
```

The automatic off timer of the plugin is only in its prereleases.
Add the plugin to `mycroft.conf`:

```json
{
  "audio_transformers": {
    "ovos-audio-transformer-plugin-ggwave": {}
  }
}
```

The stable release 0.5.0 of `ovos-dinkum-listener` loads the plugin only when the same section is also inside the `listener` section.
The plugin reads its own settings, such as `listen_timeout` and `start_enabled`, from the top-level section.
Restart OpenVoiceOS after these steps.

While the plugin listens, an audio code from a nearby speaker can send bus messages and ask for package installs.
Read the plugin README before you use it.

## What to say

| You say | Asks for | It answers, with the ggwave plugin |
| :--- | :--- | :--- |
| "start ggwave" | on | "enabling audio QR codes for 15 minutes" |
| "allow audio data" | on | "enabling audio QR codes for 15 minutes" |
| "turn on data over sound" | on | "enabling audio QR codes for 15 minutes" |
| "disable audio codes" | off | "audio QR codes already disabled" |
| "ggwave off" | off | "audio QR codes already disabled" |

Other languages work too, for example "inicia ggwave" (pt-PT), "démarre ggwave" (fr-FR) and "starte ggwave" (de-DE).

## Limits

- A voice request to turn ggwave off does not reach the plugin. The skill answers "audio QR codes already disabled".
  The [bus messages page](docs/bus-messages.md#state-of-the-listener) gives the cause.
- After a request to turn on, the prerelease plugin turns the listener off after its `listen_timeout`.
  The default is 300 seconds. The "15 minutes" in the answer does not set this time.
- With a `listen_timeout` of 0 or less, the plugin has no off timer.
  It listens until the listener service restarts, or until a program sends `ovos.ggwave.disable` on the message bus.
- A restart of the listener service stops the listener, unless the plugin setting `start_enabled` is true.

## Settings

The settings file is `~/.config/mycroft/skills/ovos-skill-ggwave.openvoiceos/settings.json`.

| Key | Default | Effect |
| :--- | :--- | :--- |
| `persona_store_url` | `https://raw.githubusercontent.com/TigreGotico/ovos-persona-marketplace/master/personas.jsonl` | The list of personas for the [persona install message](docs/persona-install.md). |

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Voice commands](docs/voice-commands.md) | The sentences, the answers and the languages. |
| [Bus messages](docs/bus-messages.md) | The messages of the skill and the state that it keeps. |
| [Persona install](docs/persona-install.md) | How a bus message installs a persona. |
| [Audio transformers, OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/audio-transformers/) | How audio plugins such as ggwave run in the listener. |

## License

Apache-2.0
