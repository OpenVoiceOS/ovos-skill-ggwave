# Voice commands
<!-- agent-hint
covers: the intents, the English sentence patterns, the answers and the languages
source: ovos_skill_ggwave/__init__.py, ovos_skill_ggwave/locale/
generated: no
verify: python3 docs/check_examples.py
see: bus-messages.md
-->

This page gives the sentences that the skill accepts and the answers that it speaks.

The skill has two intents.
`enable_ggwave.intent` asks the plugin to listen. `disable_ggwave.intent` asks it to stop.

## English sentences

In a pattern, `(a|b)` means one of the words.

`locale/en-US/enable_ggwave.intent`:

```text
(enable|turn on|start|activate|allow) (ggwave|audio code|audio codes|audio qr code|audio qr codes|audio data|data over sound)
(ggwave|audio code|audio codes|audio qr code|audio qr codes|audio data|data over sound) (on|enabled)
```

`locale/en-US/disable_ggwave.intent`:

```text
(disable|turn off|stop|deactivate|disallow|shutdown) (ggwave|audio code|audio codes|audio qr code|audio qr codes|audio data|data over sound)
(ggwave|audio code|audio codes|audio qr code|audio qr codes|audio data|data over sound) off
```

## Answers

The skill picks an answer from its own on or off state.

| Dialog | When the skill speaks it | en-US text |
| :--- | :--- | :--- |
| `ggwave_enabled` | A request to turn on, and the state is off. | "enabling audio QR codes for 15 minutes" |
| `ggwave_already_enabled` | A request to turn on, and the state is on. | "audio QR codes already enabled" |
| `ggwave_disabled` | A request to turn off, and the state is on. | "disabling audio QR codes" |
| `ggwave_already_disabled` | A request to turn off, and the state is off. | "audio QR codes already disabled" |

With the ggwave plugin, the state stays off.
Thus you hear only the first and the last answer.
See [State of the listener](bus-messages.md#state-of-the-listener).

## Languages

The table gives one sentence for each request in some of the languages.
Each sentence comes from the intent files of that language.
For da-DK, the names of the audio codes come from `ggwave.entity`.

| Language | Turn on | Turn off |
| :--- | :--- | :--- |
| pt-PT | "inicia ggwave" | "desativa códigos de áudio" |
| pt-BR | "inicie ggwave" | "desabilite códigos de áudio" |
| es-CO | "iniciar ggwave" | "desactivar códigos de audio" |
| fr-FR | "démarre ggwave" | "désactive les codes audio" |
| it-IT | "attiva i dati audio" | "disattiva i codici audio" |
| de-DE | "starte ggwave" | "Audiocodes deaktivieren" |
| nl-NL | "start ggwave" | "schakel audiocodes uit" |
| da-DK | "start ggwave" | "deaktiver lydkoder" |
| kab | "senker ggwave" | "sens tingalin n umeslay" |
| hi-IN | not supported | not supported |
| bn-IN | not supported | not supported |
| mwr | not supported | not supported |

To print all the languages of the skill, run this command in a clone:

```bash
ls ovos_skill_ggwave/locale
```

To correct a sentence or an answer, or to translate the skill, use [OVOS Localize](https://openvoiceos.github.io/beta-technical-manual/ovos-localize-tutorial/).

---

[← Prev](index.md) · [Home](index.md) · [Next →](bus-messages.md)
