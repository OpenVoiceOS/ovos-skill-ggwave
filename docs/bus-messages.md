# Bus messages
<!-- agent-hint
covers: the messages that the skill receives and sends, its state and its timer
source: ovos_skill_ggwave/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: persona-install.md
-->

This page is for a developer who connects the skill to a plugin or to another service.

## Messages that the skill receives

| Message | What the skill does |
| :--- | :--- |
| `ggwave.enabled` | Sets its state to on and starts a timer of 900 seconds. |
| `ggwave.disabled` | Sets its state to off. |
| `ovos.persona.install.index` | [Installs a persona](persona-install.md). |

## Messages that the skill sends

| Message | When | Data |
| :--- | :--- | :--- |
| `ovos.ggwave.enable` | A voice request to turn on, and the state is off. | none |
| `ovos.ggwave.disable` | A voice request to turn off, and the state is on. | none |
| `ovos.pip.install` | A persona install, one message for each solver. | `{"packages": ["<solver>"]}` |
| `mycroft.audio.play_sound` | The end of a persona install. | `{"uri": "snd/acknowledge.mp3"}` |

The two ggwave requests keep the context of the voice request.

## State of the listener

The state is off when the skill starts.
Only `ggwave.enabled` sets it to on. A voice request does not change it.

The ggwave plugin reports its state with `ovos.ggwave.enabled` and `ovos.ggwave.disabled`.
The skill listens for `ggwave.enabled` and `ggwave.disabled`, without the `ovos.` prefix.
Thus the skill does not learn that the plugin listens.

```mermaid
sequenceDiagram
    participant U as User
    participant S as GGWave skill
    participant P as ggwave plugin
    U->>S: "start ggwave"
    S->>P: ovos.ggwave.enable
    S->>U: "enabling audio QR codes for 15 minutes"
    P-->>S: ovos.ggwave.enabled (the skill ignores it)
    U->>S: "ggwave off"
    S->>U: "audio QR codes already disabled"
```

The prerelease plugin stops on its own timer. A second request to turn on starts that timer again.

## Timer of the skill

When the skill receives `ggwave.enabled`, it schedules the event `ggwave.timeout` 900 seconds later.
At that time the skill sets its state to off. It sends no message to the plugin.
When the state is on, a voice request to turn off cancels this event.
The message `ggwave.disabled` does not cancel it.

---

[← Prev](voice-commands.md) · [Home](index.md) · [Next →](persona-install.md)
