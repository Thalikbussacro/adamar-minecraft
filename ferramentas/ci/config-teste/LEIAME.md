# Configuração só do teste automático

O que está aqui é copiado por cima de `run/config/` antes de o cliente de teste abrir.
Serve para desligar o que prende o jogo numa tela e impediria o teste de entrar no mundo.
Não vai para o pack do jogador.

| Arquivo | O que desliga | Motivo |
| --- | --- | --- |
| `chunksmith/config.json` | Pré-geração ao abrir o mundo | Segura a entrada atrás de uma tela de progresso. No pack ela fica ligada |
