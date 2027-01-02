# Como abrir o pack no computador

Passo a passo para o dono olhar o pack dentro do jogo. Serve para o que o teste automático não vê: aparência de perto, horizonte, FPS, som, teclas.

**Situação deste roteiro**

- O passo do instalador (baixar os mods pelo endereço do pack) foi testado num Windows limpo pelo teste automático, em 01/01/2027, com o pack a inteiro: 51 mods de cliente, 161 MB, pacote de recursos e shader incluídos. A primeira instalação levou 8 segundos na máquina de teste, e a abertura seguinte não baixa nada de novo.
- Os cliques dentro do Prism Launcher seguem como **NÃO TESTEI**. São o caminho normal do Prism com packwiz. O que sair diferente deve ser anotado em `docs/PROBLEMAS.md`. Os nomes dos campos das abas "Java" e "Comandos personalizados" foram acertados em 01/01/2027 pelas telas do Prism do dono.

## O que é preciso

- Conta da Microsoft com o Minecraft Java.
- Prism Launcher, em <https://prismlauncher.org/download/>.
- Cerca de 8 GB de memória livre para o jogo.

## Qual pack abrir

**O pack a é o pack do projeto.** Os outros ficam para comparação.

| Pack | O que é | Endereço do pack |
| --- | --- | --- |
| a | O pack do projeto: terreno do UltraTerraForged com o preset "Adamar", riachos do Streams Reflowing, sobrevivência, campo e ambientação | `https://raw.githubusercontent.com/Thalikbussacro/adamar-minecraft/main/packs/a/pack.toml` |
| base | Mesmos mods, com o terreno do jogo original. Controle | `https://raw.githubusercontent.com/Thalikbussacro/adamar-minecraft/main/packs/base/pack.toml` |
| b | Terreno de reserva (Tectonic com Dynamic Waters) | `https://raw.githubusercontent.com/Thalikbussacro/adamar-minecraft/main/packs/b/pack.toml` |
| c | Pack de teste: o pack a com clima vivo (tempo por região). Ver a seção "Pack c" | `https://raw.githubusercontent.com/Thalikbussacro/adamar-minecraft/main/packs/c/pack.toml` |

Cada pack vira uma instância separada no Prism.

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
4. Marcar "Sobrescrever Configurações Globais". No campo **"Comandos de Pré-Inicialização"**, colar a linha abaixo. Nas versões novas do Prism existe também um campo "Comandos de Pré-Carregamento", logo acima: esse fica vazio. Em versões antigas o campo certo se chama "Comando de pré-lançamento".

   ```
   "$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/Thalikbussacro/adamar-minecraft/main/packs/a/pack.toml
   ```

5. Na mesma tela de configurações, aba "Java". A aba tem três blocos, e cada coisa vai no seu:
   - "Instalação do Java", com o campo "Executável Java": deixar **desmarcado**. Esse campo é o caminho do programa Java, não recebe argumento. Desmarcado, o Prism escolhe o Java sozinho;
   - "Memória": marcar e pôr "Uso Máximo de Memória" em 8192 MiB;
   - "Argumentos Java": marcar e colar, na caixa grande, `-XX:+UseZGC -XX:+ZGenerational`. É a recomendação do Distant Horizons para o jogo não engasgar. Sem isso ele avisa no chat a cada entrada.
6. Fechar e iniciar a instância. Uma janela pequena baixa os mods. Depois o jogo abre.

A cada vez que a instância abre, o instalador confere o pack e baixa o que mudou. Não é preciso baixar mod nenhum à mão.

Se o instalador reclamar que um arquivo veio diferente do esperado, esperar cinco minutos e abrir de novo. O endereço público leva alguns minutos para acompanhar uma mudança recém-enviada ao repositório.

## Primeira entrada num mundo

- Na tela "Criar Mundo", o tipo de mundo deve vir como UltraTerraForged, com o preset "Adamar", e com uma aba de terreno que mostra o mapa do mundo antes de criar. Isso foi lido no código do mod e configurado no pack. NÃO TESTEI na tela.
- **A primeira entrada num mundo novo demora alguns minutos. É esperado.** São duas esperas seguidas:
  1. O Streams Reflowing planeja os riachos da região antes de o mundo abrir. A tela mostra o progresso dele. No executor do teste automático, bem mais fraco que um computador de jogo, isso levou de 4 a 8 minutos.
  2. O Chunksmith pré-gera 768 blocos em volta do ponto de nascimento e só então solta o jogador.
  
  NÃO TESTEI o tempo num computador de jogo. Anotar quanto levou (problemas 6 e 20).
- Ao andar para longe do ponto de nascimento, o terreno novo pode demorar a aparecer. O Streams Reflowing planeja os riachos de cada região nova antes de os chunks saírem. O autor do mod recomenda pré-gerar a área de jogo. Se incomodar, avisar: dá para aumentar a pré-geração ou baixar a precisão do mod.
- O First Aid New mostra um aviso de tela cheia na primeira entrada, explicando a regra de nocaute. Fecha com o botão de confirmar.
- O Weather Glass escreve uma nota no chat na primeira entrada, sobre o Particle Rain. É só informação.

## O que vem no pack a

- **Terreno**: UltraTerraForged com o preset "Adamar": rio principal largo, afluentes e campo longo.
- **Riachos e lagos**: Streams Reflowing. Riachos que seguem o relevo até o rio, lagos em várias alturas, correnteza que leva barco e folha rio abaixo, espuma em queda d'água.
- **Itens e inventário**: item fica deitado no chão e só sai com tecla. Inventário em grade, com tamanho de item.
- **Sobrevivência**: temperatura do corpo, sede, vida por parte do corpo, começo de jogo com pedra lascada.
- **Campo e comida**: estações do ano, cozinha e colheita, comida que estraga.
- **Som**: som de fundo por bioma e hora, eco em caverna, passos por tipo de chão, chuva com som conforme o bloco.
- **Ar**: chuva e neve em partículas com vento, gota e geada no vidro, respingo e cascata na água, vagalumes, folhas que caem, juntam no chão e boiam, bafo no frio, poeira de caverna, brasa de fogueira, arco-íris depois da chuva, pássaros e mariposas de enfeite, pegadas, esteira de quem nada.
- **Luz e céu**: tocha na mão ilumina, noite escura de verdade, chama que tremula, lanterna e placa que balançam, céu noturno com Via Láctea.
- **Corpo e bichos**: corpo visível em primeira pessoa, câmera que inclina de leve, comida que some a cada mordida, animais com animação mais viva.
- **Mundo**: neve debaixo das árvores, sentar em degrau e laje.
- **Shader**: Complementary Reimagined instalado e desligado. A tecla K liga. Pesa na placa de vídeo.

A lista completa, com o motivo de cada mod e o que ficou de fora, está em `docs/AMBIENTACAO.md`.

## Teclas

| Tecla | O que faz |
| --- | --- |
| Tab | Abre o inventário |
| E | Pega o item sob a mira |
| P | Lista de jogadores |
| F6 | Liga e desliga o corpo em primeira pessoa |
| K | Liga e desliga o shader. Vem desligado |
| O | Abre a lista de shaders |

As três primeiras valem numa instância nova. Numa instância que já abriu antes, o jogo mantém as teclas antigas.

## Roteiro de teste de 15 minutos

Anotar o que agradou, o que incomodou e o que quebrou. Mandar as notas no chat, do jeito que saírem.

1. **Criar o mundo**. A prévia do terreno aparece na tela "Criar Mundo"? Quanto tempo leva até o jogo soltar o jogador? Vale marcar no relógio.
2. **Olhar em volta (2 min)**. O horizonte distante aparece sem degrau na emenda com o terreno perto? FPS parado e andando.
3. **Ir até um rio (3 min)**. O rio grande agrada de perto? Os riachos e lagos novos agradam? A água corre? Há paredão demais na margem? Para achar o rio, usar a aba de terreno da criação de mundo ou subir num morro.
4. **Teclas e itens (2 min)**. Quebrar um bloco: o item fica deitado no chão? Sai com E? Tab abre o inventário em grade? O que acontece com item que não cabe?
5. **Sobrevivência (1 min)**. A barra de sede aparece acima da fome? O medidor de temperatura aparece?
6. **Chuva e vidro (2 min)**. Com `/weather rain`: a chuva em partículas agrada? Pôr alguns blocos de vidro e olhar as gotas. O som da chuva muda perto de folha e de pedra?
7. **Noite (2 min)**. Com `/time set midnight`: o escuro agrada ou pesa? A tocha na mão ilumina em volta? O céu com Via Láctea agrada? Pendurar uma lanterna numa cerca e ver se balança.
8. **Corpo e câmera (1 min)**. Olhar para baixo: o corpo aparece? A inclinação da câmera ao virar incomoda? F6 desliga o corpo.
9. **Shader (opcional)**. Apertar K: agrada? Quanto cai o FPS? Apertar K de novo desliga.

Os comandos `/weather` e `/time` precisam de mundo criado com comandos ligados.

## Pack c: clima vivo, para ver

O pack c é o pack a com o LocalizedWeather. O tempo deixa de ser um só para o mundo inteiro: cada região de 256 blocos tem o seu, a tempestade anda com o vento, e de fora dá para ver a cortina de chuva e o céu escuro do lado dela.

- Criar uma segunda instância e usar o endereço do pack c no comando de pré-lançamento.
- `/weather rain` e `/weather thunder` passam a valer só para a região onde o jogador está. `/localweather` diz o tempo do lugar, de onde vem o vento e onde está a tempestade mais próxima.
- Para ver a chuva de fora: `/weather thunder`, depois andar ou voar uns 400 blocos e olhar para trás.
- **Risco conhecido**: num teste automático com chuva, o jogo travou ao fechar o mundo, na etapa "Saving worlds". Aconteceu uma vez em cinco entradas. Usar um mundo de teste, sem nada a perder. Se travar ao sair, fechar o jogo pelo gerenciador de tarefas e avisar.

## Se algo der errado

- Tela preta, fechamento ou erro: o arquivo `logs/latest.log` da instância ajuda a achar a causa. Mandar o arquivo ou as últimas 50 linhas.
- Um mod incomoda: dizer qual. A camada dele sai do pack e some do jogo na abertura seguinte.
- Para repetir um mundo da régua, usar a mesma seed. As seeds estão em `camadas/seeds.txt` e `camadas/seeds-validacao.txt`. Copiar o número sem as aspas para o campo de seed.
