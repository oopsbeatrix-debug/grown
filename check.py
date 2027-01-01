# stories.json 모양 검사: 앱이 받아들이는 조건과 같다
import json,re,sys
C={'발명','자연','마음','역사','생각','과학','세상','예술','경제','운동','책'}
d=json.load(open('stories.json',encoding='utf-8'));bad=[]
for k,a in d.items():
    if not re.fullmatch(r'\d{4}-\d\d-\d\d',k) or len(a)!=3: bad.append((k,'day'));continue
    for x in a:
        if x['c'] not in C: bad.append((k,'c'))
        if not all(isinstance(x[y],str) and 0<len(x[y])<90 for y in 'ctqe'): bad.append((k,x['t'],'len'))
        if not(2<=len(x['s'])<=4 and all(0<len(y)<130 for y in x['s'])): bad.append((k,x['t'],'s'))
        if not x['src']['u'].startswith('https://') or len(x['src']['n'])>40: bad.append((k,x['t'],'src'))
        if re.search(r'[<>]',json.dumps(x,ensure_ascii=False)): bad.append((k,x['t'],'tag'))
print('BAD' if bad else 'OK',bad,sorted(d));sys.exit(bool(bad))
