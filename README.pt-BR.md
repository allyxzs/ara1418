<p align="center"><img src="assets/demo.gif" alt="ARA 1418 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1418 logo" width="120"></p>

# ARA 1418 — Comet Watch

**Brilho, cauda e visibilidade de cometas planejados para a sua próxima noite limpa — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1418/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1418 transforma a lei clássica de magnitude de cometas `m = H + 5·log10(Δ) + 2.5·n·log10(r)` numa tabela de planejamento: magnitude aparente, comprimento estimado da cauda em graus e uma nota de visibilidade de 0–100 que penaliza elongação solar pequena e Lua brilhante. Ele diz se cada cometa é alvo de olho nu, binóculos ou telescópio — ou se não vale a viagem.

- Lei de magnitude com H, inclinação n, r heliocêntrico e Δ geocêntrico
- Gráfico-herói em leque de caudas escalado pelo comprimento estimado
- Nota de visibilidade com penalidades de elongação e luar
- CLI + API JSON local, demonstração determinística offline
- Trilingual interface EN (default) / PT / ES with saved preference

## Interface

![ARA 1418](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python 3, standard library only)

```bash
./bin/ara1418 demo
./bin/ara1418 plan exemplo/comets.json
./bin/ara1418 grafico assets/grafico.svg
./bin/ara1418 serve   # http://127.0.0.1:14180
make check
```

## Demonstração determinística

```text
ARA 1418 — Comet Watch (demo, 2026-12-18)
- C/2026 A1 (Fictional)    mag   5.23  tail  5.32°  score  67.7  naked_eye
- C/2025 K2 (Fictional)    mag   9.50  tail  1.21°  score  23.7  telescope
- 12P/Fictional            mag  10.35  tail  0.72°  score   0.0  too_faint
3 comets · brightest mag 5.23 · best score 67.7
```

## Exemplo de entrada

Dados fictícios e fixos (data de referência 2026-12-18), totalmente offline. Veja [`exemplo/`](exemplo/).

## API local

| Method | Route | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1418","porta":14180}` — verificação de saúde |
| GET | `/api/demo` | dados determinísticos da demonstração |
| POST | `/api/plan` | calcula a partir de um objeto JSON (ou `{"items":[...]}`) |

## Testes

```bash
make check
```

Os testes cobrem a lei de magnitude, a estimativa de cauda, as penalidades da nota, as faixas de veredito, a página trilíngue (mesmas chaves i18n em EN/PT/ES, seletor, preferência salva) e os três READMEs linkados.

## Privacidade

Tudo roda na sua máquina: o servidor escuta só em `127.0.0.1`, sem telemetria, sem CDN e sem chamada de rede externa. Suas entradas nunca saem do computador.

## Limites honestos

Só estimativas: a atividade de cometas é notoriamente imprevisível e explosões acontecem. O modelo de cauda é uma heurística grosseira de planejamento, não uma efeméride — confira uma efeméride atual (ex.: Minor Planet Center) para posições antes de observar. Os cometas da demonstração são fictícios.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
