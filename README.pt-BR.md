# ARA 1326 · Guia de Música Tradicional

**English** · [Português](README.pt-BR.md) · [Español](README.es.md) — [README.md](README.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Um fole de sanfona que desdobra histórias e roteiros de música tradicional.

Família ARA 13xx · Cultura, Memória & Futuro. Local e privado, só biblioteca padrão, zero dependências.

## O que faz

ARA 1326 conta histórias e roteiros de música tradicional. The web interface is complete in English, Portuguese and Spanish (EN/PT/ES selector, preference saved in localStorage, English by default). The same core powers the CLI, the JSON API and the page, always on `127.0.0.1:13260`.

Formato de entrada: paradas com name, region, theme, stage (opening/context/encounter/celebration/reflection), minutes, storyDepth (0-100) e accessibility (0-100), mais budgetMinutes. See [`exemplo/stops.json`](exemplo/stops.json).

## Demo offline (saída real)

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

## Print da interface

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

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

## Testes

`make check` runs the test suite (including trilingual UI/README checks), regenerates the chart and diffs it byte for byte, and runs the demo and the example command.

## Privacidade

Local and private: binds only to `127.0.0.1:13260`, no external network, no CDN, no telemetry, no accounts. Your collection data never leaves this machine.

## Limites honestos

Ele raciocina apenas sobre o JSON que você fornece. Não busca catálogos, áudios, bases de direitos nem fontes oficiais, e não verifica titularidade, autenticidade ou atribuição cultural. As pontuações são heurísticas transparentes para organizar seu próprio acervo — confirme direitos e contexto com as pessoas e instituições envolvidas antes de publicar ou reutilizar qualquer material.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
