# Medidas

## 02/01/2027. WorldGenesis 0.3.2

| Amostra | 0.3.1 | 0.3.2 |
| --- | --- | --- |
| 384, seeds 1–100 | 67/100 | 77/100 |
| 384, seeds 1001–1100 | 60/100 | 72/100 |
| 768, seeds 2001–2100 | 77/100 | 77/100 |

Clima pareado: 100/100, latitude predominante, influência costeira comprovada dentro do modelo. [Dados](apoio/worldgenesis/rodada-02.json).

## 02/01/2027. Ensaio local WorldGenesis

Java 21 compilou a ponte. Passaram os testes de CRC, leitura, origem, interpolação, periodicidade e extensão polar nas três resoluções. Na grade 384, 67 das 100 seeds passaram nos 27 critérios. Ver [falhas por seed](../packs/worldgenesis/fonte/resultados.json). O teste local do instalador parou na resolução DNS de api.curseforge.com.


Resultado das conferências, por versão do pack. Seed sempre como texto, entre aspas.

| Data | Commit | Camadas | Servidor | Cliente | Observação |
| --- | --- | --- | --- | --- | --- |
| 01/01/2027 | fb54dd0 | c1-desempenho | OK, carga em 6,7 s, 20 TPS | OK, entrou num mundo e fechou | Rodada 1. Fluxo inteiro em 2 min e meio |
| 01/01/2027 | aab63c2 | c1 e c3 (base) | OK, carga em 6,6 s, 20 TPS, 0 erros | OK | Rodada 3. Distant Horizons só no cliente |
| 01/01/2027 | 9325c6a | c1, c3, c4 (base) e terreno (b) | OK nos três packs, 0 erros | OK nos três packs | Rodada 4. Pack a sem o gerador |
| 01/01/2027 | 250f944 | base, a, b com a seed 1 | Mundo criado e pré-gerado nos três | a: OK, com um erro do World Preview | Rodada 6. Pré-geração: base 18,7, a 27,9, b 13,7 chunks por segundo |
| 01/01/2027 | f65825d | base, a, b | OK nos três | base e b: OK. a: OK falso, sem mods instalados | Rodada 7. Furo do teste corrigido na rodada 8 |
| 01/01/2027 | 645658e | base, a, b | OK nos três, com 9, 10 e 12 mods conferidos | OK nos três, com 12, 14 e 16 arquivos | Rodada 9. Régua 3: pontos automáticos base 5, a 26, b 22, de 60 |
| 01/01/2027 | d55a605 | a2 sem World Preview, com a configuração da etapa 4 | OK, 0 erros, 10 mods | OK, 0 erros, 13 arquivos | Rodadas 13 e 14 |
| 01/01/2027 | cb2e0bf | base, a com o preset Adamar, b | OK nos três, 0 erros | OK nos três, 0 erros | Rodada 16. Pack a sem World Preview e com a configuração da etapa 4 |
| 01/01/2027 | e4d18ce | a e base com a camada de sobrevivência | OK nos dois, 14 e 13 mods, 1 aviso do Cold Sweat | a: OK, sem o First Aid New | Rodada 19. Régua 6: rio 9 de 10, campo 9 de 10, travessia 5 de 10 |
| 01/01/2027 | 55c662c | a e base com as camadas c5 e c6 | OK nos dois, 18 e 17 mods | a: OK, 20 arquivos, sem o First Aid New | Rodada 20 |
| 01/01/2027 | a799f8a | packs c (clima vivo) e m (mundo em toro), ao lado de a e base | a, base e c: OK. m: planeta inteiro gerado, 36.990 chunks a 12,5 por segundo | a, c na chuva e c de noite: OK. m: abriu, estourou o limite de 15 minutos | Rodada 31 |
| 01/01/2027 | 0c16dab | instalação do pack a inteiro num Windows limpo | | 51 mods, 161 MB, 8 segundos na primeira instalação, 2 na abertura seguinte | Teste de instalação em Windows |
| 01/01/2027 | 229e3a9 | régua 8: a, k (corte de biomas), m (toro), seed 11 | três mundos de 3.072 blocos medidos | | Emenda do toro: 0,8 bloco de altura. Corte de biomas: 2 biomas a menos, relevo igual |
| 01/01/2027 | 64c19e7 | a e base com o clima vivo. Packs de teste w, t, g | a, base e g: OK | base, t e w: OK. Clientes do pack a em andamento | Rodada 32, parcial |
| 01/01/2027 | 05fe2fd | pack a sem o clima vivo, pack c com ele | a e base: OK | a: cliente, chuva e noite OK. c: cliente, chuva e neve OK | Rodada 33. O travamento ao fechar o mundo não se repetiu |
| 01/01/2027 | 3b1edd4 | régua 9: a contra g (Geophilic), seeds 11 a 13 | seis mundos medidos | | Terreno idêntico. Pré-geração 16,7 contra 15,2 chunks por segundo |
| 01/01/2027 | f5c9e51 | planetas de teste n1, n2 e n4 (arranjo de continentes), seed 11 | três planetas de 3.072 blocos medidos inteiros | | Rodada 34. 7, 8 e 6 massas de terra. Maior sobre menor: 2,2, 2,3 e 2,6 |
| 02/01/2027 | 00abd815 | WorldGenesis 0.3.1, atlas seed "11" | OK, 413 s, 32 JARs, 20 TPS | OK, 52 JARs, First Aid retirado no teste | 67/100 seeds com 27 critérios completos, [evidência](WORLDGENESIS.md) |
