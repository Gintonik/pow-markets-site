import os
R=[("Lech Zürs","Austria",80,92.0),("Mt. Hood Timberline","Oregon",41.9,58.5),("Willamette Pass","Oregon",24.1,50.8),("Revelstoke","British Columbia",50,37.0),("Alta","Utah",15,33.0),("Dachstein West","Austria",45,33.0),("Verbier","Switzerland",35,32.2),("Crans-Montana","Switzerland",30,32.1),("Grand Targhee","Wyoming",26.6,25.4),("Hinterstoder","Austria",40,21.0),("Kurodake","Japan",20,20.0),("Stevens Pass","Washington",21.5,15.3),("Alyeska","Alaska",25,15.2),("Crystal Mountain","Washington",24.1,2.6)]
f=lambda x:("%.1f"%x).removesuffix(".0")
rows=""
for n,p,l,v in R:
    y=v>=l; c="yes" if y else "no"
    rows+=f'''<li class="{c}"><span class="name">{n}<small>{p}</small></span><span class="track" aria-hidden="true"><i class="bar" style="width:{v}%"></i><i class="line" style="left:{l}%"></i></span><span class="num"><b>{f(v)} cm</b><small>line {f(l)}</small></span><span class="out">{c.upper()}</span></li>
'''
yes=sum(v>=l for _,_,l,v in R); assert (len(R),yes)==(14,6)
html=open("template.html",encoding="utf-8").read().replace("@@ROWS@@",rows)
open("index.html","w",encoding="utf-8",newline="\n").write(html)
