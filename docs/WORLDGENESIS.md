# WorldGenesis — integração 0.3.1
02/01/2027, GPT / Codex

## Resultados da primeira rodada

- [Código e pack](https://github.com/Thalikbussacro/adamar-minecraft/tree/00abd815cc800b66b8acade86dff266e54a46034/packs/worldgenesis).
- [Compilação, 100 seeds e validação do atlas](https://github.com/Thalikbussacro/adamar-minecraft/actions/runs/53306749323), sucesso. 67/100 seeds passaram por todos os 27 critérios. Compilação Java 21 e leitura do atlas na CI. Validação local nas três resoluções, inclusive 7.077.888 amostras em 1536 × 768.
- [Montagem e testes de jogo](https://github.com/Thalikbussacro/adamar-minecraft/actions/runs/53306749285), montagem concluída. As demais réguas da rodada ainda estavam em execução às 11h11 de Brasília.
- [Servidor](https://github.com/Thalikbussacro/adamar-minecraft/tree/ci-relatorios/00abd815cc800b66b8acade86dff266e54a46034/worldgenesis.servidor.md), sucesso. 413 s até a carga, linha Done (355.440s)!, 32 JARs no servidor. 20 TPS após a carga. Log completo no artefato 18469787357 registra descoberta de worldgenesis-0.3.1.jar e WGA3 seed=11 dimensions=384x192 origin=229,62 elevation=120.0.
- [Cliente](https://github.com/Thalikbussacro/adamar-minecraft/tree/ci-relatorios/00abd815cc800b66b8acade86dff266e54a46034/worldgenesis.cliente.md), sucesso. 52 JARs presentes, First Aid retirado somente pelo procedimento de teste existente. Artefato 18469169000. O [log do trabalho](https://github.com/Thalikbussacro/adamar-minecraft/actions/runs/53306749285/job/165084909573) registra o atlas e entrada do jogador em (3.5, 144.0, 1.5), seguida de salvamento e encerramento do servidor integrado. As capturas mostram terreno junto ao jogador. A seed usada pelo cliente para outros detalhes do terreno não foi comprovada, portanto o resultado não constitui teste pareado completo.
- [Servidor de controle a](https://github.com/Thalikbussacro/adamar-minecraft/tree/ci-relatorios/00abd815cc800b66b8acade86dff266e54a46034/a.servidor.md), sucesso. 495 s até a carga. O erro de integração Cold Sweat / Thirst apareceu igualmente no controle e na variante. Uma execução por variante não demonstra ganho de desempenho.

## Instalação de ensaio

Usar instância nova, Minecraft 1.21.1, NeoForge 21.1.269 e Java 21. O bootstrap original do Packwiz deve estar na pasta da instância conforme [JOGAR.md](JOGAR.md). Endereço fixo do pack montado e testado:

```
"$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/Thalikbussacro/adamar-minecraft/5b0d71a64dd5b2917aec09419a6839a7e3ac84ba/packs/worldgenesis/pack.toml
```

Usar seed "11" e preset Adamar. Atlas incluído e carregado automaticamente. Nunca abrir saves de produção com esta variante. Instalação em Windows e uso do Prism com esta variante específica ainda não executados.

## Lacunas

Atlas fixo por instância. O adaptador altera a borda continental e os campos climáticos usados pelo UltraTerraForged. A extensão polar artificial foi tratada no amostrador, mas a continuidade física dos polos e a travessia da emenda não foram testadas dentro do jogo. A visão em primeira pessoa não comprova correspondência global da costa, rios ou biomas. Menu próprio, parâmetros internos, atlas por mundo e integração com Exotic Worlds continuam pendentes.

A próxima rodada deve usar a régua existente para gerar e ler chunks em torno do spawn com a seed "11", medir a correspondência entre atlas e blocos e registrar a distribuição dos erros. O protótipo local de comparação do resumo NPZ já passou por ensaio sintético. A publicação e execução desse comparador aguardam o encerramento da rodada atual para evitar cancelamento automático dos testes em curso. Não promover à main antes das verificações.
