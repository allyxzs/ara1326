# ARA 1326 · Guía de Música Tradicional

**English** · [Português](README.pt-BR.md) · [Español](README.es.md) — [README.md](README.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Un fuelle de acordeón que despliega historias y rutas de música tradicional.

Familia ARA 13xx · Cultura, Memoria y Futuro. Local y privado, solo biblioteca estándar, cero dependencias.

## Qué hace

ARA 1326 cuenta historias y rutas de música tradicional. The web interface is complete in English, Portuguese and Spanish (EN/PT/ES selector, preference saved in localStorage, English by default). The same core powers the CLI, the JSON API and the page, always on `127.0.0.1:13260`.

Formato de entrada: paradas con name, region, theme, stage (opening/context/encounter/celebration/reflection), minutes, storyDepth (0-100) y accessibility (0-100), más budgetMinutes. See [`exemplo/stops.json`](exemplo/stops.json).

## Demo sin conexión (salida real)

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

## Captura de la interfaz

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutar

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

## Pruebas

`make check` runs the test suite (including trilingual UI/README checks), regenerates the chart and diffs it byte for byte, and runs the demo and the example command.

## Privacidad

Local and private: binds only to `127.0.0.1:13260`, no external network, no CDN, no telemetry, no accounts. Your collection data never leaves this machine.

## Límites honestos

Razona solo sobre el JSON que proporcionas. No busca catálogos, audios, bases de derechos ni fuentes oficiales, y no verifica titularidad, autenticidad ni atribución cultural. Las puntuaciones son heurísticas transparentes para organizar tu propio acervo: confirma derechos y contexto con las personas e instituciones involucradas antes de publicar o reutilizar cualquier material.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
