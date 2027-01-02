import sys,re
txt=open(sys.argv[1],encoding='utf-8').read()
for bloco in re.split(r'\n(?=### |## )', txt):
    ls=[l for l in bloco.splitlines() if l.strip()]
    if not ls: continue
    if ls[0].startswith('## '): print('\n== '+ls[0][3:]); continue
    if not ls[0].startswith('### `mr') and not ls[0].startswith('### `cf'): continue
    cab=ls[0][4:]
    if ls[0].startswith('### `cf'):
        print('CF '+cab+' | '+' | '.join(l.strip()[:150] for l in ls[1:5])); continue
    if any('Não existe' in l for l in ls): print('NAO EXISTE  '+cab); continue
    desc=ls[1][2:] if len(ls)>1 else ''
    lic=next((l for l in ls if l.startswith('- Licença')),'')
    m=re.search(r'Licença: (.+?)\. Cliente: (\w+)\. Servidor: (\w+)\. Downloads: (\d+)\. Atualizado: ([\d-]+)',lic)
    sem=next((l for l in ls if 'Sem versão' in l),None)
    vers=[l.strip() for l in ls if l.startswith('  - ')]
    est=next((l for l in ls if l.startswith('- Versões para')),'')
    e=re.search(r'Estável mais nova: (.+)\.$',est)
    lc=m.group(1).replace('LicenseRef-All-Rights-Reserved','ARR').replace('LicenseRef-','') if m else '?'
    head=f'{cab} | {lc} | c:{m.group(2)[:3]} s:{m.group(3)[:3]} | {int(m.group(4))//1000}k | {m.group(5)[2:]}' if m else cab
    if sem: print(head+' | SEM VERSAO'); continue
    dep='';first=''
    if vers:
        d=re.search(r'Dependências: (.+)\.$',vers[0]); dep=d.group(1) if d else ''
        v0=re.match(r'- `([^`]+)` \((\w+), ([\d-]+), [^,]+, ([\d.]+) MB',vers[0])
        first=f'{v0.group(1)} {v0.group(2)} {v0.group(3)[2:]} {v0.group(4)}MB' if v0 else ''
    print(f'{head} | est: {e.group(1) if e else "?"} | nova: {first} | deps: {dep} | {desc[:110]}'[:470])
