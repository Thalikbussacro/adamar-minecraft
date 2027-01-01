# Instalação em Windows pelo endereço público

- Resultado: OK
- Sistema: Microsoft Windows [Version 10.0.26100.34034]
- Java: openjdk version "21.0.13.1" 2026-11-17 LTS
- O que o teste faz: roda o packwiz-installer-bootstrap com o endereço público do pack, como o Prism Launcher faz ao abrir a instância. Não abre o jogo.

## Pack p

- Endereço: `https://raw.githubusercontent.com/Thalikbussacro/adamar-minecraft/main/packs/p/pack.toml`
- Situação: OK
- Mods de cliente esperados: 1. Arquivos .jar na pasta mods: 1, com 1 MB
- Primeira instalação: 7 segundos. Segunda abertura: 2 segundos
- Arquivos de configuração que chegaram: 5
- Preset de terreno presente: não
- Teclas de fábrica presentes (config/yosbr/options.txt): sim
- Pacotes de recurso: 
- Shaders: 

Fim da primeira instalação:

```
Modpack name: Ru�nas de Adamar, pack de confer�ncia
Checking local files...
Comparing new files...
Validating existing files...
Resolving CurseForge metadata...
(1/6) Downloaded itemphysic.json
(2/6) Downloaded dayz_inventory.properties
(3/6) Downloaded options.txt
(4/6) Downloaded itemphysic-client.json
(5/6) Downloaded config.json
(6/6) Downloaded Weather Glass
Finished successfully!
```

Segunda abertura:

```
Loading pack file...
Loading MultiMC pack file...
MultiMC not detected
Checking local files...
(1/1) Modpack is already up to date!
Finished successfully!
```

