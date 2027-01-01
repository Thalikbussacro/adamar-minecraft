# Configuração comum

Tudo que está nesta pasta é copiado para dentro de cada pack de `packs/` na montagem, no mesmo caminho. Este arquivo não é copiado.

- A fonte é esta pasta. As cópias dentro de `packs/<pack>/` são geradas. Não editar a cópia.
- Configuração que só vale para um pack fica direto em `packs/<pack>/`, num arquivo que não exista aqui.
- Configuração que só vale no cliente de teste fica em `ferramentas/ci/config-teste/`.

## O que está aqui

| Arquivo | Para quê |
| --- | --- |
| `config/chunksmith/config.json` | Pré-geração ao entrar num mundo novo: raio de 768 blocos, tudo gravado em disco. São cerca de 9.400 chunks. Desceu de 1.024 na rodada 28, porque o Streams Reflowing já acrescenta minutos à criação do mundo. O jogo espera a pré-geração acabar antes de soltar o jogador. Número de partida, ainda não medido num computador de jogo |
| `config/itemphysic.json` | Liga a coleta manual do ItemPhysic (`pickup.customPickup`). Andar por cima do item não coleta. O resto fica no padrão do mod |
| `config/itemphysic-client.json` | Mostra a tecla na dica de coleta |
| `config/dayz_inventory.properties` | Liga o tamanho de item (`itemSizes`). O resto é o padrão do mod |
| `config/yosbr/options.txt` | Só as teclas que o projeto muda: inventário em Tab, coleta em E, lista de jogadores em P. O YOSBR copia para o `options.txt` na primeira abertura e não mexe depois. **A primeira linha, `version:3955`, é obrigatória**: sem ela o jogo trata o arquivo como de versão antiga, tenta converter as teclas, falha e ignora o arquivo inteiro (descoberto na rodada 25) |
| `config/yosbr/options.txt`, linhas `resourcePacks` e `incompatibleResourcePacks` | Ligam o pacote de recursos Fresh Animations numa instância nova. O nome do arquivo precisa acompanhar a versão do pacote em `camadas/c10-corpo.txt` |
| `config/particular-common.toml` | Desliga no Particular a ondinha de chuva na água, que o Particle Rain já desenha, e as folhas caindo, que são do Rustling Leaves. Arquivo parcial: o mod completa o resto com os valores de fábrica |
| `config/iris.properties` | Deixa o shader Complementary Reimagined escolhido e desligado. O nome do arquivo precisa acompanhar a versão em `camadas/c12-shader.txt` |
