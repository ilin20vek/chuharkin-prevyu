#!/usr/bin/env python3
"""Страница предпросмотра рилсов Чухаркина (задача 1865, Игорь 07.12: «хочу увидеть страницу предпросмотра
рилсов Чухаркина с обложками, текстами для ютуба»). Состав - только выданные (proshka/vydacha/chuharkin-17-11.json),
тексты - youtube_nazvanie / youtube_opisanie из листа как есть, обложка - o/<NN>.jpg, если сделана системой
(этап 10.7, obl_chuh_b.py), иначе эскиз строк oblozhka_stroki с пометкой «в работе».
    python3 kod/sobrat.py   -> index.html рядом"""
import json, os, html, re
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = json.load(open('/home/dev/CLAUDE/proshka/vydacha/chuharkin-17-11.json', encoding='utf-8'))
L = V['listdir']
seen, porядок = set(), []
for x in V['vydano']:
    if x['list'] not in seen:
        seen.add(x['list']); porядок.append(x['list'])

def pole(d, k):
    r = (d.get('rilsy') or [{}])[0]
    return r.get(k) or d.get(k) or ''

e = html.escape
def rils(k):
    return 'рилс' if k%10==1 and k%100!=11 else ('рилса' if k%10 in (2,3,4) and k%100 not in (12,13,14) else 'рилсов')
kart, net = [], []
for i, n in enumerate(porядок, 1):
    f = f'{L}/list-{n}.json'
    if not os.path.exists(f):
        net.append((n, 'ролик выдан, но его листа нет в папке партии - тексты и обложку взять неоткуда, на странице его нет')); continue
    d = json.load(open(f, encoding='utf-8'))
    naz, op = pole(d, 'youtube_nazvanie'), pole(d, 'youtube_opisanie')
    st = d.get('oblozhka_stroki') or []
    st = [re.sub(r'[\[\]]', '', s) for s in st]
    obl = os.path.exists(f'{HERE}/o/{n}.jpg')
    if obl:
        vid = f'<img src="o/{n}.jpg" alt="{e(" ".join(st))}" loading="lazy">'
    else:
        vid = ('<div class="eskiz"><div class="metka">обложка в работе</div>'
               + ''.join(f'<div class="s{j}">{e(s)}</div>' for j, s in enumerate(st[:2]))
               + '<div class="pod">строки обложки из листа</div></div>')
        net.append((n, 'обложка картинкой ещё не сделана (этап 10.7), показаны её строки'))
    if not naz or not op:
        net.append((n, 'в листе нет названия или описания для YouTube'))
    kart.append(f'''<article>
<div class="obl">{vid}</div>
<div class="txt"><div class="nom">№ {i} <span>лист {e(n)}</span></div>
<h2>{e(naz)}</h2>
<button class="kop" data-t="{e(naz)}">скопировать название</button>
<p class="op">{e(op)}</p>
<button class="kop" data-t="{e(op)}">скопировать описание</button></div>
</article>''')

gotovo = sum(1 for n in porядок if os.path.exists(f'{HERE}/o/{n}.jpg'))
stroki_net = ''.join(f'<tr><td>{e(n)}</td><td>{e(p)}</td></tr>' for n, p in net)
page = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Чухаркин: рилсы для YouTube</title>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=PT+Sans:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{{--bg:#f6f3ee;--fg:#1d1b18;--mut:#6b655c;--ak:#E4252B;--card:#fff;--line:#e4ded4}}
@media (prefers-color-scheme:dark){{:root{{--bg:#151412;--fg:#ece8e1;--mut:#a39c90;--card:#1f1d1a;--line:#34302a}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font:18px/1.5 "PT Sans",sans-serif}}
header,main,footer{{max-width:980px;margin:0 auto;padding:0 16px}}
header{{padding-top:32px}}h1{{font:700 34px/1.15 Oswald,sans-serif;margin:0 0 8px}}h1 b{{color:var(--ak)}}
.lead{{color:var(--mut);margin:0 0 24px}}
article{{display:grid;grid-template-columns:240px 1fr;gap:24px;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;margin:0 0 16px}}
.obl img,.eskiz{{width:100%;aspect-ratio:9/16;border-radius:8px;display:block;object-fit:cover}}
.eskiz{{background:#111;color:#fff;display:flex;flex-direction:column;justify-content:flex-end;padding:16px;font-family:Oswald,sans-serif;text-transform:uppercase;position:relative}}
.eskiz .s0{{font-size:24px;line-height:1.1}}.eskiz .s1{{font-size:24px;line-height:1.1;color:var(--ak);margin-bottom:28px}}
.eskiz .metka{{position:absolute;top:12px;left:12px;font:700 14px "PT Sans";background:var(--ak);padding:2px 8px;border-radius:4px;text-transform:none}}
.eskiz .pod{{font:16px "PT Sans";opacity:.6;text-transform:none}}
.nom{{font:700 16px "PT Sans";color:var(--ak)}}.nom span{{color:var(--mut);font-weight:400}}
h2{{font:700 22px/1.25 "PT Sans";margin:6px 0 8px}}.op{{white-space:pre-wrap;margin:16px 0 8px}}
.kop{{font:16px "PT Sans";border:1px solid var(--line);background:transparent;color:var(--fg);border-radius:6px;padding:6px 12px;cursor:pointer}}
.kop.ok{{border-color:var(--ak);color:var(--ak)}}
table{{border-collapse:collapse;width:100%;font-size:16px}}td{{border-top:1px solid var(--line);padding:8px 6px;vertical-align:top}}
footer{{color:var(--mut);font-size:16px;padding-bottom:40px}}
@media (max-width:640px){{article{{grid-template-columns:1fr}}.obl{{max-width:280px}}h1{{font-size:28px}}}}
</style></head><body>
<header><h1>Всеволод Чухаркин: <b>{len(kart)} {rils(len(kart))}</b> для YouTube</h1>
<p class="lead">Канал «Русский Культурный Центр СТОГЛАВ». Съёмка 17.11. Выдано {len(porядок)}, на странице {len(kart)}: {', '.join(n for n,p in net if 'листа нет' in p)} без листа (строка внизу). Порядок - как выдавали. Обложек сделано {gotovo} из {len(kart)}, у остальных показаны строки будущей обложки. Тексты - из листов, как прошли проверку. На YouTube ничего не выложено.</p></header>
<main>{"".join(kart)}
<h2>Чего нет и почему</h2><table>{stroki_net}</table></main>
<footer>Собрано 07.12.2026. Предпросмотр для Игоря, не для рассылки.</footer>
<script>
document.querySelectorAll('.kop').forEach(b=>b.onclick=()=>{{navigator.clipboard.writeText(b.dataset.t).then(()=>{{const t=b.textContent;b.textContent='скопировано';b.classList.add('ok');setTimeout(()=>{{b.textContent=t;b.classList.remove('ok')}},1500)}})}});
</script></body></html>'''
open(f'{HERE}/index.html', 'w', encoding='utf-8').write(page)
print('карточек', len(kart), 'обложек', gotovo, 'чего нет', len(net))
