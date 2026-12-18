<p align="center"><img src="assets/demo.gif" alt="ARA 1418 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1418 logo" width="120"></p>

# ARA 1418 — Comet Watch

**Brillo, cola y visibilidad de cometas planificados para tu próxima noche despejada — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1418/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1418 convierte la ley clásica de magnitud de cometas `m = H + 5·log10(Δ) + 2.5·n·log10(r)` en una tabla de planificación: magnitud aparente, longitud estimada de la cola en grados y una nota de visibilidad de 0–100 que penaliza la elongación solar pequeña y la Luna brillante. Te dice si cada cometa es objetivo a simple vista, con binoculares o telescopio — o si no vale el viaje.

- Ley de magnitud con H, pendiente n, r heliocéntrico y Δ geocéntrico
- Gráfico héroe en abanico de colas escalado por la longitud estimada
- Nota de visibilidad con penalizaciones de elongación y luz lunar
- CLI + API JSON local, demostración determinista sin conexión
- Trilingual interface EN (default) / PT / ES with saved preference

## Interfaz

![ARA 1418](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python 3, standard library only)

```bash
./bin/ara1418 demo
./bin/ara1418 plan exemplo/comets.json
./bin/ara1418 grafico assets/grafico.svg
./bin/ara1418 serve   # http://127.0.0.1:14180
make check
```

## Demostración determinista

```text
ARA 1418 — Comet Watch (demo, 2026-12-18)
- C/2026 A1 (Fictional)    mag   5.23  tail  5.32°  score  67.7  naked_eye
- C/2025 K2 (Fictional)    mag   9.50  tail  1.21°  score  23.7  telescope
- 12P/Fictional            mag  10.35  tail  0.72°  score   0.0  too_faint
3 comets · brightest mag 5.23 · best score 67.7
```

## Ejemplo de entrada

Datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión. Mira [`exemplo/`](exemplo/).

## API local

| Method | Route | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1418","porta":14180}` — comprobación de estado |
| GET | `/api/demo` | datos deterministas de la demostración |
| POST | `/api/plan` | calcula desde un objeto JSON (o `{"items":[...]}`) |

## Pruebas

```bash
make check
```

Las pruebas cubren la ley de magnitud, la estimación de la cola, las penalizaciones de la nota, las bandas de veredicto, la página trilingüe (mismas claves i18n en EN/PT/ES, selector, preferencia guardada) y los tres README enlazados.

## Privacidad

Todo corre en tu máquina: el servidor escucha solo en `127.0.0.1`, sin telemetría, sin CDN y sin llamadas de red externas. Tus datos nunca salen de la computadora.

## Límites honestos

Solo estimaciones: la actividad de los cometas es notoriamente impredecible y hay estallidos. El modelo de cola es una heurística burda de planificación, no una efeméride — consulta una efeméride actual (p. ej. Minor Planet Center) para posiciones antes de observar. Los cometas de la demostración son ficticios.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
