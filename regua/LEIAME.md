# Régua de mundo

A régua compara os geradores de terreno com as mesmas seeds e as mesmas medidas. É a etapa 2 do roteiro.

- `pedido.txt` diz quais packs, quais seeds e que raio. Mudar esse arquivo e enviar ao ramo `main` roda a régua.
- Cada mundo é gerado num servidor de teste, pré-gerado com o Chunksmith e lido por `ferramentas/mapa.py`.
- O mundo lido fica guardado no GitHub. Ao mudar só a medição, a régua é refeita em poucos minutos, sem gerar de novo.
- `versao-do-resumo.txt` muda quando a leitura do mundo muda. Trocar o número força gerar tudo de novo.
- `packs/<pack>/versao-do-mundo.txt` muda quando o terreno daquele pack muda: mod de terreno novo, versão nova ou configuração nova. Trocar o número força gerar os mundos daquele pack de novo. Acrescentar mod que não mexe no terreno não exige troca.
- `medir-de-novo.txt` serve para refazer só a medição, com os mundos guardados.
- O resultado sai no ramo `ci-relatorios`, no arquivo `REGUA.md` da raiz, com os mapas lado a lado.

As metas e os pesos são os da etapa 2 do plano. O que a medição automática cobre e o que fica para o olho do dono está em `docs/REGUA.md`.
