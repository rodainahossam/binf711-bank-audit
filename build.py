"""Builds index.html (single self-contained file) from template.html + sources.json + items.json."""
import json
t=open('template.html',encoding='utf-8').read()
t=t.replace('team:"Domains are split two per auditor (8 items… 10 items each, 40 total). Edit the member names in the data file."','team:"Domains are split two per auditor (10 items each, 40 total). Edit the member names in the TEAM constant in index.html."')
t=t.replace('عدّل أسماء الأعضاء في ملف البيانات.','عدّل أسماء الأعضاء في الثابت TEAM داخل index.html.')
src=json.dumps(json.load(open('data/sources.json',encoding='utf-8')),ensure_ascii=False).replace('</','<\\/')
its=json.dumps(json.load(open('data/items.json',encoding='utf-8')),ensure_ascii=False).replace('</','<\\/')
out=t.replace('/*SOURCES*/',src).replace('/*ITEMS*/',its)
open('index.html','w',encoding='utf-8').write(out)
print("built index.html", len(out.encode())//1024, "KB")
