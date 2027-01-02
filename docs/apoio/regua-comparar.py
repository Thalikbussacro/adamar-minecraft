import json, subprocess, sys
R6, R7 = sys.argv[1], sys.argv[2]
def ler(ref, caminho):
    r = subprocess.run(['git', 'show', f'origin/ci-relatorios:{ref}/{caminho}'], capture_output=True, text=True)
    return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else None
print('seed | pack | água% | doce% | rio (blocos, largura) | cursos>1000 | campo% | travessia ok% (paredão%, água larga%) | casas fora do chão% (n) | chunks/s | carga s')
for n in sys.argv[3:]:
    for pack, ref in (('a', R6), ('a8', R7)):
        m = ler(ref, f'{pack}.mundo-{n}/metricas.json'); e = ler(ref, f'{pack}.mundo-{n}/execucao.json')
        if not m:
            print(f'{n} | {pack} | sem resultado ainda'); continue
        r = m['rio']; t = m['travessia']; es = m['estruturas']; e = e or {}
        print(f"{n} | {pack} | {m['agua_pct']} | {m['agua_doce_pct']} | {r['comprimento']}, {r['largura_mediana']} | {m['cursos_acima_de_1000']} | {m['linha_de_campo']['pct']} | {t['ok_pct']} ({t['com_muito_paredao_pct']}, {t['com_agua_larga_pct']}) | {es.get('casas_fora_do_chao_pct')} ({es.get('casas')}) | {e.get('chunks_por_segundo')} | {e.get('segundos_ate_carga', e.get('carga_s'))}")
