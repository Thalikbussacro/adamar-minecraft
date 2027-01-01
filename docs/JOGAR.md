# Como abrir um pack no computador

Passo a passo para o dono olhar um pack dentro do jogo. Serve para o que o teste automático não vê: aparência, horizonte, FPS, menus.

**Situação deste roteiro: NÃO TESTEI no Windows.** O teste automático instala o pack com o mesmo instalador (packwiz-installer), mas a partir de uma pasta local e no Linux. Os passos abaixo são o caminho normal do Prism Launcher com packwiz. O que sair diferente deve ser anotado em `docs/PROBLEMAS.md`.

## O que é preciso

- Conta da Microsoft com o Minecraft Java.
- Prism Launcher, em <https://prismlauncher.org/download/>.
- Cerca de 8 GB de memória livre para o jogo.

## Qual pack abrir

**O pack a é o pack do projeto.** Os outros dois ficam para comparação: o base é o jogo com o terreno original, e o b é o terreno de reserva (Tectonic com Dynamic Waters).

## Os três packs

| Pack | Terreno | Endereço do pack |
| --- | --- | --- |
| base | Jogo original, como controle | `https://raw.githubusercontent.com/Thalikbussacro/adamar-minecraft/main/packs/base/pack.toml` |
| a | UltraTerraForged | `https://raw.githubusercontent.com/Thalikbussacro/adamar-minecraft/main/packs/a/pack.toml` |
| b | Tectonic com Dynamic Waters | `https://raw.githubusercontent.com/Thalikbussacro/adamar-minecraft/main/packs/b/pack.toml` |

Cada pack vira uma instância separada no Prism. Dá para ter os três ao mesmo tempo.

## Criar a instância

1. Abrir o Prism Launcher e entrar com a conta da Microsoft (canto superior direito, "Contas").
2. Clicar em "Adicionar instância". Escolher "Personalizado".
3. Em versão do Minecraft, escolher **1.21.1**.
4. Em carregador de mods, escolher **NeoForge**, versão **21.1.269**.
5. Dar um nome, por exemplo "Adamar A", e confirmar.

## Ligar a instância ao pack

1. Baixar o arquivo `packwiz-installer-bootstrap.jar` em <https://github.com/packwiz/packwiz-installer-bootstrap/releases>.
2. No Prism, clicar na instância com o botão direito e escolher "Pasta". Entrar na pasta `minecraft` (em algumas versões aparece como `.minecraft`). Copiar o arquivo `.jar` para dentro dela.
3. Clicar na instância com o botão direito e escolher "Editar". Abrir "Configurações" e a aba "Comandos personalizados".
4. Marcar "Comandos personalizados". No campo "Comando de pré-lançamento", colar a linha abaixo, trocando o endereço pelo do pack desejado:

   ```
   "$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/Thalikbussacro/adamar-minecraft/main/packs/a/pack.toml
   ```

5. Na mesma tela de configurações, aba "Java", marcar "Memória" e pôr o máximo em 8192 MB.
6. Fechar e iniciar a instância. Uma janela pequena baixa os mods. Depois o jogo abre.

A cada vez que a instância abre, o instalador confere o pack e baixa o que mudou. Não é preciso baixar mod nenhum à mão.

## Primeira entrada num mundo

- O pack pré-gera o terreno em volta do ponto de nascimento ao entrar num mundo novo (Chunksmith). Com o raio atual, de 1.024 blocos, a estimativa é de poucos minutos num processador de oito núcleos. O jogo só solta o jogador quando a pré-geração acaba. O número é um ponto de partida e ainda vai ser ajustado (problema 6).
- Para repetir um mundo da régua, usar a mesma seed. As seeds estão em `camadas/seeds.txt`. Copiar o número sem as aspas para o campo de seed.
- As coordenadas que aparecem nos relatórios da régua (começo e fim do maior rio, melhor reta de campo) servem para ir até o lugar com `/tp`.

## O que já vem configurado no pack a

- Terreno: UltraTerraForged com o preset "Adamar". A tela de criar mundo tem uma aba de terreno com o mapa do mundo antes de criar.
- Teclas: inventário em Tab, coleta do item sob a mira em E, lista de jogadores em P. Valem numa instância nova. Numa instância que já abriu antes, o jogo mantém as teclas antigas.
- Andar por cima de um item não coleta. O item fica deitado no chão.
- Sobrevivência: temperatura do corpo, sede, vida por parte do corpo e começo de jogo com pedra lascada.
- Campo e comida: estações do ano, cozinha e colheita do Farmer's Delight, comida que estraga.
- O First Aid New mostra um aviso de tela cheia na primeira entrada num mundo, explicando a regra de nocaute. Fecha com o botão de confirmar.

## O que olhar e anotar

- O mundo parece real? Rio, campo, serra, costa.
- O horizonte distante aparece sem degrau na emenda com o terreno perto?
- FPS parado e voando. Travadas.
- No pack a: a prévia da tela "Criar Mundo" bate com o mundo?
- No pack a: os rios agradam de perto? Tem riacho, rio médio e rio largo?
- As três teclas funcionam? O item fica no chão e sai com E? O que acontece com item que não cabe no inventário?
- A barra de sede aparece no painel do inventário?
- No pack b: os rios aparecem na prévia do World Preview?
- Qualquer erro, tela preta ou fechamento. O arquivo `logs/latest.log` da instância ajuda a achar a causa.
