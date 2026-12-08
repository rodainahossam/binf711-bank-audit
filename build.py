"""Builds index.html (single self-contained file) from template.html + sources.json + items.json."""
import json
t=open('template.html',encoding='utf-8').read()
src=json.dumps(json.load(open('data/sources.json',encoding='utf-8')),ensure_ascii=False).replace('</','<\\/')
its=json.dumps(json.load(open('data/items.json',encoding='utf-8')),ensure_ascii=False).replace('</','<\\/')
out=t.replace('/*SOURCES*/',src).replace('/*ITEMS*/',its)
open('index.html','w',encoding='utf-8').write(out)
print("built index.html", len(out.encode())//1024, "KB")
