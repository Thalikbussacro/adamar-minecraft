# Teste de mundo

- Resultado: OK
- Pack a, Minecraft 1.21.1, NeoForge 21.1.269
- Tempo até a carga: 60s
- Linha de carga: Done (22.991s)!
- Erros no log: 0
- Avisos no log: 23
- Seed 3: "1947305586212098431"
- Pré-geração: ok. Raio de 1536 blocos em volta de [-4072, 1096]
- Chunks novos: 37128, em 2352s. Ritmo: 15.8 chunks por segundo
- Tamanho da pasta de regiões: 400 MB
- Mapa: ok

## Primeiros erros

```
```

## Linhas observadas

Total: 18

```
[01Jan2027 12:57:55.627] [main/INFO] [net.neoforged.fml.loading.moddiscovery.ModDiscoverer/SCAN]: Found mod file "ultraterraforged-1.0.5+1.21.1-neoforge.jar" [locator: {mods folder locator at /data/mods}, reader: mod manifest]
		UltraTerraForged 1.0.5+1.21.1 (ultraterraforged)
[01Jan2027 12:57:56.271] [main/INFO] [UltraTerraForged/]: Disabling TerraBlender compat
[01Jan2027 12:57:56.271] [main/INFO] [UltraTerraForged/]: Disabling World Preview compat
[01Jan2027 12:57:56.272] [main/INFO] [UltraTerraForged/]: Disabling C2ME OpenCL compat
[01Jan2027 12:57:56.273] [main/INFO] [UltraTerraForged/]: Disabling Bye Pregen compat
[01Jan2027 12:57:56.273] [main/INFO] [UltraTerraForged/]: Disabling Streams Reflowing compat
[01Jan2027 12:57:56.274] [main/INFO] [UltraTerraForged/]: Disabling Alex's Caves compat
```

## Comandos no servidor

```
> cs spawn
[Chunksmith] Center changed to -4072, 1096.

> cs shape square
[Chunksmith] Shape changed to square.

> cs radius 1536
[Chunksmith] Radius changed to 1536.

> cs start
[Chunksmith] Task started in minecraft:overworld for the square region centered at -4072, 1096 with radius 1536.

Saving the game (this may take a moment!)
Saved the game

> list
There are 0 of a max of 20 players online: 

> neoforge tps
Overworld: 20.000 TPS (0.140 ms/tick)
The Nether: 20.000 TPS (0.004 ms/tick)
The End: 20.000 TPS (0.004 ms/tick)
Overall: 20.000 TPS (0.157 ms/tick)

```

## Medidas: Pack a, seed 3

- Área medida: 3072 por 3072 blocos, 37249 chunks, centro em -4072, 1096
- Altura do mundo: de -64 a 511. Nível do mar usado: 62

### Régua

| Critério | Medida | Meta | Atingiu |
| --- | --- | --- | --- |
| Rio longo | 3963 blocos pelo curso, de -2538, 472 a -5607, 2630, segue para fora da área. Largura mediana 533. Desnível 0. Subida no meio do curso: 0 | 3.000 blocos, sem subir morro | sim |
| Campo longo | 3% das amostras em campo plano, numa reta de 1500 blocos de -4344, 632 a -2844, 632 | 80% em 1.500 blocos | não |
| Travessia | 0% de 43 caminhadas retas de 2000 blocos sem paredão a cada minuto e sem água larga. Paredões: 0.0 a cada 1.000 blocos. Com água larga: 100% | 75% em 2.000 blocos | não |

### Água e relevo

| Medida | Valor |
| --- | --- |
| Água | 99.6% da área. Mar: 35.2%. Água doce: 59.98% |
| Cursos de água doce com mais de 1.000 blocos | 1 |
| Água acima do nível do mar | 0.0% |
| Bioma de rio | 0.0%, maior trecho 0 blocos |
| Terra plana | 54.2% da terra |
| Maior área plana contínua | 85 blocos de ponta a ponta |
| Bioma de campo | 20.9% da terra |
| Maior campo plano contínuo | 7 blocos de ponta a ponta |
| Altura do chão | mínima 17, média 63.6, 95% abaixo de 64, máxima 75 |

### Maiores cursos de água doce

| # | Comprimento | Em linha reta | Largura | Desnível | Subida no meio | Em bioma de rio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 3963 | 3752 | 533 | 0 | 0 | 0% |
| 2 | 176 | 163 | 146 | 0 | 0 | 0% |
| 3 | 155 | 144 | 130 | 0 | 0 | 0% |
| 4 | 145 | 139 | 140 | 0 | 0 | 0% |
| 5 | 102 | 95 | 109 | 0 | 0 | 0% |

### Estruturas

mina abandonada: 118, câmaras de desafio: 31, portal em ruínas: 24, ruína submersa: 23, naufrágio: 20, monumento oceânico: 13, fortaleza subterrânea: 2

### Biomas mais comuns

| Bioma | Parte da área | Cor no mapa de biomas |
| --- | --- | --- |
| `minecraft:mushroom_fields` | 64.5% | `#a06e96` |
| `minecraft:deep_ocean` | 33.6% | `#1c3282` |
| `minecraft:deep_cold_ocean` | 1.6% | `#28408c` |
| `minecraft:lukewarm_ocean` | 0.2% | `#3264b4` |
| `minecraft:stony_shore` | 0.1% | `#8c8c8c` |
| `minecraft:warm_ocean` | 0.0% | `#3c82c8` |
| `minecraft:ocean` | 0.0% | `#2846a0` |

### Blocos sem cor definida

`minecraft:gold_block` (5), `minecraft:crying_obsidian` (3)

### Imagens

![mapa](a.mundo-3/mapa.jpg)

Na imagem da análise: vermelho é o maior curso de água doce, laranja são os seguintes, amarelo é a melhor reta de campo, verde claro é campo plano, quadrado branco é vila e ponto rosa é outra estrutura de superfície.

![análise](a.mundo-3/analise.jpg)

![biomas](a.mundo-3/biomas.png)
