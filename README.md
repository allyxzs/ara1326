# ARA 1326 · Traditional Music Guide

**English** · [Português](README.pt-BR.md) · [Español](README.es.md) — [README.md](README.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> An accordion bellows that unfolds stories and routes through traditional music.

Family ARA 13xx · Culture, Memory & Future. Local and private, standard library only, zero dependencies.

## What it does

ARA 1326 tells stories and builds routes through traditional music. The web interface is complete in English, Portuguese and Spanish (EN/PT/ES selector, preference saved in localStorage, English by default). The same core powers the CLI, the JSON API and the page, always on `127.0.0.1:13260`.

Input format: stops with name, region, theme, stage (opening/context/encounter/celebration/reflection), minutes, storyDepth (0-100) and accessibility (0-100), plus budgetMinutes. See [`exemplo/stops.json`](exemplo/stops.json).

## Offline demo (real output)

```console
$ ./bin/ara1326 demo
{
  "agente": "ara1326",
  "referenceDate": "2026-12-17",
  "budgetMinutes": 150.0,
  "summary": {
    "stops": 5,
    "totalMinutes": 150,
    "remainingMinutes": 0.0,
    "themes": 5,
    "regions": 5,
    "avgAccessibility": 79.0
  },
  "items": [
    {
      "name": "Praça do Forró Antigo",
      "detail": "opening · sanfona · Pernambuco · 25 min",
      "score": 84.0
    },
    {
      "name": "Casa da Congada",
      "detail": "context · congada · Minas Gerais · 35 min",
      "score": 88.0
  ... (full JSON in the demo command)
```

## Screenshot

![print](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## How to run

```sh
./bin/ara1326 demo
./bin/ara1326 route exemplo/stops.json
./bin/ara1326 grafico assets/grafico.svg
./bin/ara1326 serve        # http://127.0.0.1:13260/
./bin/ara1326 --version
make check
```

Language: Python (standard library only). CLI accepts `--lang en|pt|es`.

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1326","porta":13260}`
- `GET /api/demo` → deterministic offline demo as JSON
- `POST /api/route` → same JSON as the `route` command

## Tests

`make check` runs the test suite (including trilingual UI/README checks), regenerates the chart and diffs it byte for byte, and runs the demo and the example command.

## Privacy

Local and private: binds only to `127.0.0.1:13260`, no external network, no CDN, no telemetry, no accounts. Your collection data never leaves this machine.

## Honest limits

It reasons only over the JSON you provide. It does not fetch catalogs, audio, rights databases or official sources, and it does not verify ownership, authenticity or cultural attribution. Scores are transparent heuristics for organizing your own collection — confirm rights and context with the people and institutions involved before publishing or reusing any material.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
