import re, sys
vistos = {}
sec = None; busca = None
linhas = open(sys.argv[1], encoding='utf-8').read().splitlines()
ini = sys.argv[2] if len(sys.argv) > 2 else None
fim = sys.argv[3] if len(sys.argv) > 3 else None
ativo = ini is None
for ln in linhas:
    if ln.startswith('## '):
        sec = ln[3:]
        if ini and sec.startswith(ini): ativo = True
        elif fim and sec.startswith(fim): ativo = False
        if ativo: print('\n== ' + sec)
        continue
    if ln.startswith('### `busca'):
        busca = ln[5:].strip('`')
        if ativo: print('-- ' + busca)
        continue
    if ln.startswith('| `'):
        c = [x.strip() for x in ln.strip('|').split('|')]
        slug = c[0].strip('`')
        if slug in vistos:
            continue
        vistos[slug] = busca
        if not ativo: continue
        lic = c[2].replace('LicenseRef-All-Rights-Reserved', 'ARR').replace('LicenseRef-', '')
        dl = int(c[3]) if c[3].isdigit() else 0
        dls = f"{dl/1e6:.1f}M" if dl >= 1e6 else f"{dl//1000}k"
        lados = c[6].replace('required', 'R').replace('unsupported', '-').replace('optional', 'o').replace('unknown','?')
        print(f"{slug} | {c[1][:34]} | {lic} | {dls} | {c[5][2:]} | {lados} | {c[7][:118]}")
