# Régua de mundo

Como o projeto compara geradores de terreno. É a etapa 2 do roteiro. As metas e os pesos vêm da seção 10 do documento de pesquisa. Este arquivo explica como cada meta virou medida automática e o que continua dependendo de olhar o jogo.

O resultado da última régua fica no ramo `ci-relatorios`, arquivo `REGUA.md`, com os mapas lado a lado:
<https://github.com/Thalikbussacro/adamar-minecraft/blob/ci-relatorios/REGUA.md>

## Como roda

1. `regua/pedido.txt` diz quais packs, quais seeds de `camadas/seeds.txt` e que raio.
2. Para cada pack e cada seed, um servidor de teste cria o mundo, e o Chunksmith pré-gera um quadrado em volta do ponto de nascimento.
3. `ferramentas/mapa.py ler` lê os arquivos de região e grava um resumo compacto (`mundo.npz`): altura, bloco do topo, bioma e estruturas.
4. `ferramentas/mapa.py analisar` mede o resumo e desenha o mapa, a imagem da análise e o mapa de biomas.
5. `ferramentas/ci/regua-resumo.py` junta tudo numa tabela e num mosaico.

O resumo de cada mundo fica guardado no GitHub. Ao mudar só a medição, basta mudar `regua/medir-de-novo.txt`: a régua é refeita em minutos, sem gerar nenhum mundo.

## O que a medição cobre

| Critério do plano | Peso | Medida automática | Cobertura |
| --- | --- | --- | --- |
| 1. Rio longo: 3.000 blocos contínuos, sem trecho seco e sem rio subindo morro | 25 | Maior curso de água doce em que a lâmina de água nunca sobe, seguido pelo leito da nascente à foz | Automática |
| 2. Campo longo: reta de 1.500 blocos, 80% das amostras em bioma de campo e declive que se anda | 20 | Melhor reta de 1.500 blocos entre 16 direções, amostrada a cada 50 blocos | Automática |
| 3. Relevo: costa recortada, serra e vale reconhecíveis | 15 | Mapa com sombra de relevo, alturas, parcela de terra plana | Só apoio. A nota é do dono |
| 4. Travessia: 2.000 blocos a pé sem paredão a cada minuto e sem oceano de surpresa | 15 | 96 caminhadas retas sorteadas de 2.000 blocos | Automática |
| 5. Prévia e horizonte fiéis | 10 | Nenhuma | Só dentro do jogo |
| 6. Desempenho | 15 | Chunks por segundo na pré-geração e tamanho do mundo em disco | Medido no executor do GitHub. FPS só no computador do dono |

Conferências que reprovam uma variante:

| Conferência do plano | Medida automática |
| --- | --- |
| Vilas flutuando ou afundadas | Diferença entre a base de cada construção de vila e o terreno em volta. O pack base serve de controle |
| Servidor dedicado que não cria o mundo | O próprio teste: o servidor sobe, cria e pré-gera. Aceitar um cliente ainda não é testado |
| Estrutura apagada ou cortada por rio | Parcela de construções de vila com água por baixo. Para as outras estruturas, só a contagem |

## Definições usadas

São escolhas de medição, ajustáveis em `ferramentas/mapa.py`. Mudar uma delas muda a nota de todos os packs do mesmo jeito.

- **Água**: coluna em que o bloco mais alto, sem contar folhas, é água, alga ou gelo comum. Rio coberto por copa de árvore conta.
- **Mar**: água em bioma de oceano, mais a água no nível do mar com mais de 96 blocos de largura, qualquer que seja o bioma. **Água doce**: o resto da água, a mais de 24 blocos do mar.
- **Curso de água doce**: caminho por dentro da água doce em que a lâmina de água nunca sobe, nem um bloco. Em água parada vale ir para qualquer lado. Falha de até 2 blocos não interrompe (ponte, arco de pedra). O comprimento segue as curvas do leito. É o rio que se desce de barco da nascente à foz.
- **Desce**: diferença de altura da lâmina entre a nascente e a foz. Zero quer dizer água parada, como os rios do jogo original, que ficam todos no nível do mar.
- **Chão**: a menor altura entre o topo sólido e o topo sem folhas, alisada para tirar tronco e poste.
- **Plano**: diferença de até 3 blocos numa janela de 9 por 9.
- **Campo**: bioma cujo nome contém plains, meadow, savanna, steppe, prairie, grassland, field, shrubland, pasture ou downs. Deserto e floresta não contam.
- **Paredão**: desnível de 8 blocos ou mais em 4 blocos de caminhada. Mais de um a cada 260 blocos (um por minuto andando) reprova a caminhada.
- **Água larga**: 128 blocos seguidos de água no caminho, perto de um minuto nadando.
- **Travessia atingida**: pelo menos 3 de cada 4 caminhadas sorteadas passam.
- **Construção fora do chão**: base mais de 3 blocos acima ou abaixo do terreno em volta.

## Limites

- O mapa vê o mundo de cima. Caverna, interior de estrutura e o que fica embaixo de saliência de pedra não entram.
- A altura de naufrágio, ruína submersa e portal em ruínas não é conferida: o arquivo do mundo guarda a altura de antes do encaixe no terreno.
- A área medida fica em volta do ponto de nascimento, que cada gerador escolhe. Rio que sai da área aparece como "ou mais".
- Ritmo de pré-geração do executor do GitHub não é o do computador de jogo. Serve para comparar os packs entre si.
- Nada aqui mede FPS, horizonte do Distant Horizons, nem se a prévia bate com o mundo.

## Histórico

| Data | Rodada | Pedido | Resultado |
| --- | --- | --- | --- |
| 01/01/2027 | `f65825d` | Régua 1. Dez seeds, três packs, raio de 1.536, geradores na configuração de fábrica | Trinta mundos gerados e medidos. Serviu para achar dois defeitos da medição (mar fora de bioma de oceano, rio que subia por um afluente). Números substituídos pela régua 2 |
| 01/01/2027 | a preencher | Régua 2. Mesmos mundos, medição corrigida | Em andamento |
