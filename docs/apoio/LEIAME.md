# Roteiros de apoio

Roteiros pequenos que o agente usa para acompanhar as rodadas e ler os resultados. Não fazem parte do pack nem dos testes. Ficam aqui para não se perderem com a área de trabalho do agente.

| Arquivo | Para que serve |
| --- | --- |
| `esperar.sh <commit> [segundos] [arquivo]` | Esperar uma rodada, olhando o ramo `ci-relatorios`. Busca o ramo com a referência completa |
| `ler.sh <commit>` | Mostrar de forma curta os relatórios de uma rodada |
| `chk.sh dono/repo` | Clonar o repositório de um mod para ler licença e código. A pasta de destino vem da variável `EXT` |
| `analisar-planeta.py <pasta> <saída> <rótulo>` | A partir de `mapa.jpg` e `biomas.png` de um teste de mundo: mapa repetido lado a lado para ver a emenda, e biomas com a faixa de calor |
| `sonda-compacta.py`, `sonda-fichas.py` | Ler um relatório de sonda de mods de forma resumida |
| `regua-comparar.py` | Comparar dois packs de uma régua, seed por seed |

Regra aprendida em 01/01/2027: buscar o ramo de relatórios sempre com a referência completa, `git fetch origin "+refs/heads/ci-relatorios:refs/remotes/origin/ci-relatorios"`. Sem isso a cópia local fica parada num relatório antigo.
