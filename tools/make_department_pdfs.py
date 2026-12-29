import json,sys,html,datetime
from playwright.sync_api import sync_playwright
src=sys.argv[1]; out=sys.argv[2]; tsrc=sys.argv[3] if len(sys.argv)>3 else None
tasks=[]
for line in open(src,encoding="utf-8"):
    line=line.strip()
    if not line: continue
    i=line.find("{")
    try: o=json.loads(line[i:])
    except Exception: continue
    d=o.get("data") or {}; d["id"]=o.get("id"); tasks.append(d)
ticks={}
if tsrc:
    for line in open(tsrc,encoding="utf-8"):
        i=line.find("{")
        if i<0: continue
        try: o=json.loads(line[i:])
        except Exception: continue
        ticks[o.get("id")]=o.get("data") or {}
def ticked(t):
    k=ticks.get(t.get("id"))
    return k["done"] if k and isinstance(k.get("done"),bool) else bool(t.get("done"))
DEPTS=[("sales","Sales Department","Emily How"),("mkt","Marketing Department","Jaylyne Wong"),("ops","Operation","Kehliang Lim"),("event","Event & Trainer Department","Shushan Lim"),("yj","Director","YJ Lim")]
STAT=["Pending","In progress","TBC"]
def isd(v): return isinstance(v,str) and len(v)==10 and v[4]=="-"
def fmt(v): return f"{v[8:10]}/{v[5:7]}/{v[:4]}" if isd(v) else (v or "Pending")
today=datetime.date.today()
def key(t):
    v=t.get("due") or "Pending"
    return (0,v) if isd(v) else (1,str(STAT.index(v) if v in STAT else 9))
e=html.escape
def row(t):
    v=t.get("due") or "Pending"
    if t.get("archived"): due=f"完成 {fmt(t.get('archivedAt') or t.get('doneAt',''))}"; cls="done"
    elif ticked(t): due="✓ 已完成 · 待会议确认"; cls="ok"
    elif isd(v):
        dd=(datetime.date.fromisoformat(v)-today).days
        due=fmt(v)+(f" · 过期 {-dd} 天" if dd<0 else (" · 今天" if dd==0 else "")); cls="late" if dd<0 else ("soon" if dd<=3 else "")
    else: due=v; cls="tag"
    meta=" · ".join(x for x in [("PIC："+t["pic"]) if t.get("pic") else "",("会议："+t["meeting"]) if t.get("meeting") else ""] if x)
    box="☑" if (t.get("archived") or ticked(t)) else "☐"
    return f'<tr class="{"isdone" if t.get("archived") else ""}"><td class="b">{box}</td><td><div class="t">{e(t.get("title",""))}</div>{f"<div class=m>{e(meta)}</div>" if meta else ""}</td><td class="d {cls}">{e(due)}</td></tr>'
css="""@page{size:A4;margin:16mm 14mm}body{font-family:'Noto Sans CJK SC','Noto Sans CJK TC',sans-serif;color:#141414;font-size:11pt}
.bar{height:5px;background:linear-gradient(90deg,#2c46b5,#6db3e2 55%,#d7e443);margin-bottom:14px}
.ey{font-size:8pt;letter-spacing:.14em;color:#66665f;font-weight:700}h1{font-size:22pt;margin:2px 0}.sub{color:#66665f;font-size:9.5pt;margin:0 0 14px}
h2{font-size:14pt;margin:18px 0 4px;padding-bottom:4px;border-bottom:3px solid #2c46b5}h3{font-size:10.5pt;color:#66665f;margin:14px 0 4px}
table{width:100%;border-collapse:collapse}td{padding:7px 4px;border-bottom:1px solid #e3e3df;vertical-align:top}.b{width:18px;font-size:12pt}
.t{font-weight:500}.m{font-size:8.5pt;color:#66665f}.d{white-space:nowrap;text-align:right;font-weight:600;font-size:9.5pt}.late{color:#c8261b}.ok{color:#1d8a4a}.soon{color:#9a6a00}.tag{color:#555;font-weight:400}
.isdone .t{text-decoration:line-through;color:#888}.empty{color:#888;font-size:9.5pt}"""
files=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    for k,n,pic in DEPTS:
        mine=[t for t in tasks if t.get("dept")==k and not t.get("cancelled")]
        todo=sorted([t for t in mine if not t.get("archived") and not ticked(t)],key=key)+sorted([t for t in mine if not t.get("archived") and ticked(t)],key=key); done=sorted([t for t in mine if t.get("archived")],key=lambda t:t.get("archivedAt",t.get("doneAt","")),reverse=True)
        body=f'<div class="bar"></div><div class="ey">CPT DEVELOPMENT · UNLEASH BUSINESS POTENTIAL</div><h1>Action Items · {e(n)}</h1><p class="sub">PIC：{e(pic)} · 待完成 {len([t for t in todo if not ticked(t)])} · 待会议确认 {len([t for t in todo if ticked(t)])} · 已完成 {len(done)} · 更新日期 {fmt(today.isoformat())}</p>'
        body+="<h2>待完成</h2>"+(f"<table>{''.join(map(row,todo))}</table>" if todo else '<p class="empty">暂无待完成事项。</p>')
        body+="<h3>✅ 已完成 · 历史记录</h3>"+(f"<table>{''.join(map(row,done))}</table>" if done else '<p class="empty">还没有完成的事项。</p>')
        pg.set_content(f"<html><head><meta charset=utf-8><style>{css}</style></head><body>{body}</body></html>")
        fn=f"{out}/CPT Action Items - {n.replace(' Department','').replace('&','and')} - {pic}.pdf"
        pg.pdf(path=fn,format="A4",print_background=True); files.append(fn)
    b.close()
print("\n".join(files))
