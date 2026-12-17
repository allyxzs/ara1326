"""Core of ARA 1326: narrative route building (pure, testable)."""
STAGES=["opening","context","encounter","celebration","reflection"]
class RouteError(ValueError): pass
def _clamp(v,lo,hi): return max(lo,min(hi,v))
def validate_stop(s,i):
    if not isinstance(s,dict): raise RouteError(f"stop {i} must be an object")
    for k in ("name","region","theme"):
        if not isinstance(s.get(k),str) or not s[k].strip(): raise RouteError(f"stop {i} needs {k}")
    if s.get("stage") not in STAGES: raise RouteError(f"stop {i} stage must be one of {STAGES}")
    minutes=s.get("minutes")
    if not isinstance(minutes,(int,float)) or minutes<=0: raise RouteError(f"stop {i} needs minutes > 0")
    return {"name":s["name"],"region":s["region"],"theme":s["theme"],"stage":s["stage"],
            "minutes":minutes,"storyDepth":_clamp(float(s.get("storyDepth") or 0),0,100),
            "accessibility":_clamp(float(s.get("accessibility") or 0),0,100)}
def stop_score(s): return round(s["storyDepth"]*0.75+s["accessibility"]*0.25,1)
def route(data):
    raw=data if isinstance(data,list) else (data or {}).get("stops")
    if not isinstance(raw,list) or not raw: raise RouteError("provide a non-empty stops array")
    budget=_clamp(float((data or {}).get("budgetMinutes") or 180) if isinstance(data,dict) else 180,10,1440)
    stops=[validate_stop(s,i) for i,s in enumerate(raw)]
    for s in stops: s["score"]=stop_score(s)
    ordered=sorted(stops,key=lambda s:(STAGES.index(s["stage"]),-s["score"],s["name"]))
    chosen=[]; total=0
    for s in ordered:
        if total+s["minutes"]<=budget or not chosen:
            total+=s["minutes"]; chosen.append({**s,"cumulativeMinutes":total})
    skipped=[s["name"] for s in ordered if s not in stops or all(c["name"]!=s["name"] for c in chosen)]
    themes=sorted({s["theme"] for s in chosen}); regions=sorted({s["region"] for s in chosen})
    stages=[s for s in STAGES if any(c["stage"]==s for c in chosen)]
    return {"agente":"ara1326","referenceDate":"2026-12-17","budgetMinutes":budget,
      "summary":{"stops":len(chosen),"totalMinutes":total,"remainingMinutes":round(budget-total,1),
        "themes":len(themes),"regions":len(regions),
        "avgAccessibility":round(sum(s["accessibility"] for s in chosen)/len(chosen),1) if chosen else 0},
      "items":[{"name":s["name"],"detail":f"{s['stage']} · {s['theme']} · {s['region']} · {s['minutes']} min","score":s["score"]} for s in chosen],
      "itinerary":chosen,"themes":themes,"regions":regions,"stagesCovered":stages,"skipped":skipped,
      "input":{"stops":stops,"budgetMinutes":budget}}
DEMO_INPUT={'stops': [{'name': 'Praça do Forró Antigo', 'region': 'Pernambuco', 'theme': 'sanfona', 'stage': 'opening', 'minutes': 25, 'storyDepth': 82, 'accessibility': 90}, {'name': 'Casa da Congada', 'region': 'Minas Gerais', 'theme': 'congada', 'stage': 'context', 'minutes': 35, 'storyDepth': 94, 'accessibility': 70}, {'name': 'Terreiro do Maracatu', 'region': 'Recife', 'theme': 'maracatu', 'stage': 'encounter', 'minutes': 40, 'storyDepth': 96, 'accessibility': 65}, {'name': 'Barracão do Fandango', 'region': 'Paraná', 'theme': 'fandango', 'stage': 'encounter', 'minutes': 30, 'storyDepth': 85, 'accessibility': 75}, {'name': 'Rio do Carimbó', 'region': 'Pará', 'theme': 'carimbó', 'stage': 'celebration', 'minutes': 30, 'storyDepth': 88, 'accessibility': 60}, {'name': 'Roda de Coco', 'region': 'Paraíba', 'theme': 'coco', 'stage': 'celebration', 'minutes': 25, 'storyDepth': 84, 'accessibility': 80}, {'name': 'Varanda da Modinha', 'region': 'Goiás', 'theme': 'modinha', 'stage': 'reflection', 'minutes': 20, 'storyDepth': 79, 'accessibility': 95}, {'name': 'Feira do Xote', 'region': 'Caruaru', 'theme': 'xote', 'stage': 'celebration', 'minutes': 25, 'storyDepth': 76, 'accessibility': 92}], 'budgetMinutes': 150}
def demo(): return route(DEMO_INPUT)
def chart_svg(result=None):
    result=result or demo(); items=result["items"][:8]; height=80+len(items)*44; rows=[]
    for i,it in enumerate(items):
        y=56+i*44; wdt=round(it["score"]*5.4)
        rows.append(f'<text x="24" y="{y+16}" fill="#f5f0e8" font-family="sans-serif" font-size="14">{it["name"]}</text>'
          f'<rect x="24" y="{y+22}" width="540" height="12" rx="6" fill="#ffffff22"/>'
          f'<rect x="24" y="{y+22}" width="{wdt}" height="12" rx="6" fill="#4da3ff"/>'
          f'<text x="580" y="{y+34}" fill="#4da3ff" font-family="sans-serif" font-size="14">{it["score"]}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 {height}">'
      f'<rect width="640" height="{height}" fill="#050d1d"/>'
      '<text x="24" y="36" fill="#4da3ff" font-family="sans-serif" font-size="20" font-weight="bold">ARA 1326 · route scores</text>\n'
      +"\n".join(rows)+"\n</svg>\n")
