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

Não promover à main antes das verificações restantes.

## Medição real da seed 11 — segunda rodada, 02/01/2027

- [CI de mundo](https://github.com/Thalikbussacro/adamar-minecraft/actions/runs/53312403259), sucesso. [Relatório de execução](https://github.com/Thalikbussacro/adamar-minecraft/blob/ci-relatorios/9b8c9c6b2e75a97215fa6577c38a103df6760d58/worldgenesis.mundo-1001.md). Seed 11, raio 768 blocos a partir do spawn (0,0); 9.360 chunks novos em 523 s (17,9 chunks/s), total 9.409; aproximadamente 99 MB de regiões.
- [CI do núcleo](https://github.com/Thalikbussacro/adamar-minecraft/actions/runs/53312403293), sucesso de execução; 67/100 seeds satisfazem todos os critérios.
- O comparador offline lê o NPZ produzido pela ferramenta de leitura de chunks reais. Testes sintéticos de concordância e divergência foram executados antes da medição real.
- Amostragem densa de todas as 2.359.296 colunas (1536 × 1536 blocos); 40.132 ambíguas excluídas da classificação física. Das 2.319.164 restantes, 99,56% concordam quanto a terra/mar (99,77% de acerto balanceado). O atlas prevê mar em 10.160 colunas classificadas como terra, e terra em 5 colunas classificadas como mar. A classificação de biomas oceânicos versus não oceânicos coincide em 99,29% das colunas.
- Spawn (0,0), superfície sólida de grama Y72 no bioma plains. Confirmação local, não global. A área medida é majoritariamente terrestre. Elevação do atlas em metros não equivale a Y do jogo.
- [Dados completos (JSON)](apoio/worldgenesis/medicao-seed-11.json). A imagem de comparação foi gerada localmente; o mapa de mundo original está disponível no artefato 18472166280 da CI.
- Próximos testes obrigatórios: ampliar cobertura a outras costas e latitudes, medir continuidade de rios, clima, polos e emenda; implementar atlas por mundo com parâmetros persistentes e visualização própria; aumentar aprovação dos critérios das 100 seeds sem mascarar falhas. Não há liberação para uso em saves existentes.

## Núcleo 0.3.2 — rodada de qualidade (02/01/2027)

Três candidatos foram comparados com o 0.3.1, usando os mesmos 27 critérios e 100 seeds em cada um de dois conjuntos. Escolheu-se o primeiro candidato por equilíbrio geral: 77/100 contra 67/100 (1–100), 72/100 contra 60/100 (1001–1100). No conjunto de maior resolução (768, seeds 2001–2100), 77/100 em ambas as versões. O terceiro conjunto não demonstra ganho de aprovação. [Resultados por seed e teste de clima](apoio/worldgenesis/rodada-02.json).

Aumentou-se a diferenciação entre massa continental e oceano, a largura das cadeias de borda de placa e o tempo de transporte térmico oceânico e costeiro. Aumentou-se a dimensão do primeiro núcleo continental. Mantiveram-se os 27 critérios sem alteração. A contagem de massas piorou (1 para 5 falhas no primeiro conjunto). Não liberar para produção.

O experimento com advecção oceânica ligada e desligada em 100 seeds, relevo e vento idênticos, passou. Contraste equador/polos no mar: mínimo 29,60 °C; maior anomalia oceânica em uma célula: 13,70 °C. Influência na temperatura terrestre costeira: mediana de 0,132 °C em até cinco células; interior a partir de quinze células: 0,0058 °C; máximos locais terrestres até 7,19 °C. Alteração média de chuva costeira: mediana de 13,53 mm/ano. São medidas internas do modelo, sem calibração meteorológica. Correntes ainda exibem manchas fragmentadas; gelo, bacias e formas precisam de melhoria.

[Comparação visual seed 11](apoio/worldgenesis/rodada-02-seed11.jpg) | [seed 75](apoio/worldgenesis/rodada-02-seed75.jpg). Renderizadas offline diretamente dos campos, não screenshots do Minecraft. Foram inspecionadas também as seeds 6 e 1002. A resolução 1536 da seed 11 passou na validação estrutural Java, mas levou 4,2 s, fora da meta temporal de 2 s.

Pack experimental 0.3.2, adaptador Java 0.3.1 inalterado. Atlas regenerado da seed "11", versão de mundo 2. A prévia exporta diretamente gzip, evitando a instrução antiga de arquivo não compactado que não substituía o atlas por padrão. O helper compartilhado passou em Node, e a saída descompactada é idêntica ao atlas entregue. O Chromium local não iniciou por ausência do executável; NÃO TESTEI a interação no navegador nesta rodada. Compilação Java, validação de manifesto e leitura das 3 resoluções passaram localmente. CI de jogo da nova rodada deve comprovar a nova geografia. As evidências anteriores são específicas de 0.3.1; não reutilizar como prova de 0.3.2. Atlas por save, parâmetros internos, hidrologia real, estações e topologia física seguem pendentes.

### Diagnósticos suplementares

[CI núcleo 0.3.2](https://github.com/Thalikbussacro/adamar-minecraft/actions/runs/53318401956) concluída com sucesso. O log confirma os 77/100, teste climático pareado, exportação gzip idêntica ao atlas, compilação e verificação WGA3. [CI jogo 0.3.2](https://github.com/Thalikbussacro/adamar-minecraft/actions/runs/53318401873) iniciada; montagem passou, demais trabalhos ainda em execução no registro.

- [Diagnóstico de correntes (código)](apoio/worldgenesis/diagnostico-correntes.cjs), [dados de 100 seeds por versão](apoio/worldgenesis/diagnostico-correntes-dados.json). Testado contra campo uniforme de duas faixas e tabuleiro alternado. A mediana de componentes frios caiu de 48 para 47, quentes permaneceu 48. A fração mediana da maior anomalia fria passou de 16,93% para 19,78%, a quente de 16,25% para 18,20%. Mudança angular média mediana passou de 6,66° para 6,83°; a continuidade das direções não melhorou. Medidas preliminares, sem limiar climático calibrado.
- [Teste de parâmetros (código)](apoio/worldgenesis/test-parametros.cjs), [dados de 100 perfis](apoio/worldgenesis/parametros.json). Cobertura dos limites dos controles, seeds 0 e 4294967295, repetição determinística, origem seca, exportação WGA e seis invariantes (A01, A02, A07, A08, A09, A10): 100/100. A03 falhou em 29 perfis, A05 em 34 e A04 em 4. A05 e A04 podem ser esperadas em perfis deliberadamente quentes ou de continente único. A03 é um problema real da configuração: com 91% de oceano, vinte massas de ao menos 0,5% do mapa são impossíveis. O HTML precisa advertir sobre combinações inviáveis; não mudar o critério terrestre para esconder falhas. O formato WGA3 ainda limita a seed a 32 bits, não a toda a faixa de 64 bits do Minecraft.

Reprodução a partir da raiz, Node 24:

    node docs/apoio/worldgenesis/diagnostico-correntes.cjs packs/worldgenesis/fonte/core.cjs /tmp/diagnostico-correntes.json
    node docs/apoio/worldgenesis/test-parametros.cjs packs/worldgenesis/fonte/core.cjs /tmp/parametros.json

Os diagnósticos ficam em documentação de apoio nesta rodada, sem alteração do núcleo durante os testes de jogo. Incorporar ao workflow após calibração das metas.
