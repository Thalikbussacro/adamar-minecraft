# WorldGenesis 0.3.2 (ponte Java 0.3.1)

Variante experimental do pack a para Minecraft 1.21.1, NeoForge 21.1.269 e Java 21. Usar somente em instância separada e mundo novo. Não carregar saves anteriores nem o JAR 0.3.0 em paralelo.

## Rodada de integração

O pack herda as camadas de a. O preset Adamar usa WORLD_ORIGIN para iniciar a busca de nascimento. O atlas WGA3 comprimido acompanha o pack. O mod carrega esse arquivo automaticamente e registra WGA3 no log. Não adicionar argumento JVM. Usar a seed "11". Este ensaio usa a grade 384 × 192. A versão 0.3.0 testada manualmente usava 1536 × 768, com outra origem. A área de referência tem 36.864 × 18.432 blocos. Fora dos polos, o peso continental cai até oceano em 384 blocos. A longitude repete amostras. A travessia física das bordas ainda não foi integrada.

O atlas é fixo por instância e afeta todos os mundos com UltraTerraForged. Alterar a seed do jogo não recalcula o atlas. A origem do mapa é seca, mas isso não garante que o jogador apareça em terra. A edição anterior foi comparada com chunks reais; a nova geografia aguarda a CI. Ainda faltam seleção por save, menu próprio e geração incorporada. A prévia HTML exporta active.wga.gz; usar a mesma seed, apenas em mundo novo.

## Reproduzir os testes

Em fonte, executar com Python 3.11 ou superior, Node e JDK 21, sem otimização de asserts.

    python validar.py
    node benchmark.cjs 384 1 100
    node benchmark.cjs 384 1001 100
    node test_clima.cjs
    node test_export.cjs
    python mod/build.py CAMINHO_DAS_DEPENDENCIAS
    java -cp mod/worldgenesis-0.3.1.jar mod/Verify.java ../config/worldgenesis/active.wga.gz

Conferir os hashes em mod/sha256.txt. Usar os artefatos indicados abaixo, sem redistribuir JARs de terceiros.

- [UltraTerraForged](https://github.com/Pandaismyname1/ultraterraforged/releases/tag/1.0.5%2B1.21.1)
- [Mixin](https://maven.fabricmc.net/net/fabricmc/sponge-mixin/0.16.4+mixin.0.8.7/)
- [FML](https://maven.neoforged.net/releases/net/neoforged/fancymodloader/loader/4.0.46/)
- [Mergetool](https://maven.neoforged.net/releases/net/neoforged/mergetool/2.0.0/)

O script de compilação produz o JAR em fonte/mod. O arquivo distribuído em mods contém apenas classes do projeto e metadados. A pasta fonte não entra na instalação do jogador.
