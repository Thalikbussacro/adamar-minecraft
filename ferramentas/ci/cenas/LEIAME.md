# Cenas do teste de cliente

Uma cena prepara o mundo do teste para as fotos de tela: hora, tempo, lugar da câmera e alguns blocos à frente do jogador.

- Cada arquivo `.mcfunction` desta pasta é uma cena. Os comandos rodam uma vez, como o jogador, no lugar onde ele nasce.
- Um teste chamado `<pack> cliente-<cena>` em `camadas/testes.txt` usa a cena de mesmo nome. O teste `cliente`, sem sufixo, roda sem cena.
- A cena entra por um mod só de dados, montado na hora pelo `ferramentas/ci/teste.sh` e posto só na pasta do teste. Não faz parte do pack.
- O jogador olha para o sul (`tp @s ~ ~ ~ 0 <inclinação>`). O palco fica para o sul, em Z positivo.
- O jogo de teste fica poucos segundos dentro do mundo. Uma cena mostra uma situação só.
- A janela do jogo de teste é de 854 x 480 e a renderização é por software, sem placa de vídeo. As fotos servem para conferir que o efeito aparece, não para julgar beleza.
- Terreno distante não aparece nas fotos: o jogo sai antes de os chunks de longe serem desenhados. Por isso não há cena de paisagem.
- Cena que precisa de chão livre usa um tablado 40 blocos acima do jogador. Cavar o terreno deixa paredes sem luz.
