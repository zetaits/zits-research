"""Índices locales de Zits Research. Python 3.10+ y biblioteca estándar."""
from pathlib import Path
import argparse, re, math, unicodedata
from datetime import date

control = Path(__file__).resolve().parent
root = control.parent
weights = (20, 20, 15, 15, 10, 10, 5, 5)
errors = []
outputs = {}
def clean(s):
    return unicodedata.normalize("NFC",s.strip()).casefold()
def text(f):
    return f.read_text(encoding="utf-8-sig") if f.exists() else ""
def meta(f):
    t = text(f)
    if not t.startswith("---\n"):
        return {}
    header, sep, body = t[4:].partition("\n---\n")
    if not sep:
        errors.append(f"{f.name} · cabecera sin cerrar")
    return {k:v.strip().strip("\"'") for k,v in re.findall(r"^([\w_]+):[ \t]*(.*)$",header,re.M)}
def fieldlist(value):
    return [v.strip().strip("\"'") for v in value.strip("[]").split(",") if v.strip()]
def link(f):
    return "[["+f.stem+"]]"
def table(headers, rows):
    def row(values):
        return "| "+" | ".join(str(s).replace("|","\\|") for s in values)+" |"
    return "\n".join([row(headers),row(["---"]*len(headers)),*(row(r) for r in rows)]) if rows else "Sin entradas."
def generate(title,body):
    f = control/(title+".md")
    outputs[f] = f"# {title}\n[[Panel de investigación]] · [[Método de selección]] · [[Mapa de estrategias]]\n\n> Índice automático de [[actualizar.py]]. Edita las fichas o el diario para actualizarlo.\n\n{body.strip()}\n"
def targets(t):
    return [a.split("|")[0].split("#")[0].strip() for a in re.findall(r"\[\[([^\]\n]+)\]\]",t)]
def score(m,b):
    if m.get("filtro_"+b,"pendiente") not in ("pendiente","superado","fuera"):
        raise ValueError("filtro no reconocido")
    if m.get("filtro_"+b)!="superado":
        if m.get("notas_"+b):
            raise ValueError("hay puntos sin superar el filtro")
        return
    if clean(m["estado"]) not in ("candidata","en validación","simulado","complemento","en uso"):
        raise ValueError("estado no elegible para puntuación")
    if clean(m["confianza"]) not in ("baja","media","alta"):
        raise ValueError("confianza no válida")
    dd=float(m["caida_"+b])
    if not math.isfinite(dd) or not 0<=dd<=10:
        raise ValueError("caída fuera del filtro")
    levels=[int(x) for x in fieldlist(m["notas_"+b])]
    if len(levels)!=len(weights) or not all(0<=x<=4 for x in levels):
        raise ValueError("se requieren ocho niveles enteros de 0 a 4")
    return sum(w*n for w,n in zip(weights,levels))/4,dd

def method(m):
    # Las fichas anteriores a la sesión 20 pueden carecer del bloque entero.
    keys = ("fase", "via", "competencia", "capacidad")
    if not any(k in m for k in keys):
        return None
    if not all(m.get(k) for k in keys):
        raise ValueError("bloque de método incompleto")
    if m["fase"] not in ("Descubierta", "En investigación", "Ventaja hipotética",
                         "En medición", "Ventaja observada", "En desarrollo",
                         "Validada", "Bloqueada", "Descartada"):
        raise ValueError("fase no reconocida")
    if m["via"] not in ("Competitiva", "Operativa", "Capacidad suficiente", "Por determinar"):
        raise ValueError("vía de acceso no reconocida")
    if (m["fase"] == "Descartada") != clean(m["estado"]).startswith("descartad"):
        raise ValueError("descarte incompatible con el estado")
    if m["fase"] == "Validada" and (clean(m.get("confianza","")) != "alta" or
            not any(m.get("filtro_"+b)=="superado" for b in ("1250","2000"))):
        raise ValueError("validación sin confianza alta y filtro superado")
    return [m[k] for k in keys]

def build():
    folder=root/"01 Estrategias"
    mapping=folder/"Mapa de estrategias.md"
    covered={clean(x.split("/")[-1].removesuffix(".md")) for x in targets(text(mapping))}
    inventory, rejected, queue, priorities, names=[],[],[],{},{}
    methods=[]
    scores={"1250":[],"2000":[]}
    for f in sorted(folder.glob("*.md"),key=lambda p:clean(p.name)):
        if f==mapping:
            continue
        m=meta(f)
        if clean(f.stem) not in covered:
            errors.append(f"Falta en mapa · {f.stem}")
        aliases=fieldlist(m.get("aliases",""))
        for title in [f.stem]+aliases:
            if clean(title) in names:
                errors.append(f"Duplicado · {title} en {f.stem} y {names[clean(title)]}")
            names[clean(title)]=f.stem
        try:
            state=m["estado"]
            info=method(m)
            if info:
                methods.append([link(f),*info])
            date.fromisoformat(m["revision"])
            inventory.append([link(f),state,", ".join(aliases) or "—",m["revision"]])
            if clean(state).startswith("descartad"):
                rejected.append([link(f),m["motivo"],m["reabrir"],m["revision"]])
            if m.get("prioridad"):
                n=int(m["prioridad"])
                if n<1 or n in priorities or clean(state) not in ("pendiente","candidata","en validación","simulado","complemento","baja prioridad"):
                    raise ValueError("prioridad no válida, repetida o incompatible con el estado")
                priorities[n]=f.stem
                queue.append([n,link(f),m["prueba"]])
            for b in scores:
                result=score(m,b)
                if result:
                    pts,dd=result
                    scores[b].append((pts,dd,link(f),m["confianza"],m["revision"]))
        except (KeyError,ValueError) as err:
            errors.append(f"{f.name} · revisar {err}")
    generate("Inventario de oportunidades",f"{len(inventory)} fichas. Para pistas sin ficha consulta [[Banco de hipótesis]].\n\n"+table(["Estrategia","Estado de la ficha","Alias", "Revisión"],inventory)+"\n\n## Revisiones por segmento\nSolo fichas con el bloque de [[Segmentos, competencia y capacidad]]. La fase refleja la evidencia disponible.\n\n"+table(["Ficha","Fase","Vía","Competencia","Capacidad o bloqueo"],methods))
    generate("Registro de descartes","Descartes para el objetivo individual. Las pausas, exclusiones y actividades fuera de foco se conservan por separado en [[Mapa de estrategias]].\n\n"+table(["Estrategia","Motivo","Reabrir si cambia","Revisión"],rejected))
    body="## Próximas pruebas\nEste orden refleja qué conviene comprobar primero. No estima beneficios. La capacidad suficiente admite métodos comunes. Ver [[Segmentos, competencia y capacidad]].\n\n"+table(["Orden","Ficha","Prueba decisiva"],sorted(queue))
    for b,label in [("1250","1.250"),("2000","2.000")]:
        rows=[[f,format(p,".2f").replace(".",","),c,str(d).replace(".",",")+" %",rev] for p,d,f,c,rev in sorted(scores[b],key=lambda x:(-x[0],x[1],x[2]))]
        body+=f"\n\n## Comparables con {label} €\n\n"+(table(["Ficha","Sobre 100","Confianza","Caída evaluada","Revisión"],rows) if rows else "Ninguna ficha acredita todavía todos los filtros. Sin puntuaciones imputadas.")
    generate("Ranking de candidatas",body)
    legacy={"Sesión inicial":("2026-12-28",1,"Inventario inicial y auditoría de Liquity"),
            "Repetición de ZitsKeepers":("2026-12-28",2,"Medición de elegibilidad. Pausa como vía principal"),
            "Cartera de ZitsKeepers":("2026-12-28",3,"Ocho protocolos simulados con banca común. Pausa"),
            "Redes de recursos domésticos":("2026-12-29",4,"Dos vías descartadas para el objetivo individual")}
    history=[]
    for f in (root/"05 Sesiones").glob("*.md"):
        if f.stem=="Como continuar":
            continue
        m=meta(f)
        try:
            if f.stem in legacy:
                day,order,result=legacy[f.stem]
            else:
                day,order,result=m["fecha"],int(m.get("orden",5)),m["resultado"]
            date.fromisoformat(day)
            history.append((day,order,link(f),m.get("tipo","investigación"),result))
        except (KeyError,ValueError) as err:
            errors.append(f"{f.name} · revisar {err}")
    generate("Historial de investigación",table(["Fecha","Sesión","Tipo","Resultado"],[[day,t,k,r] for day,o,t,k,r in sorted(history,reverse=True)]))
    print(f"{len(inventory)} fichas, {len(rejected)} descartes, {len(queue)} prioridades, {len(history)} sesiones.")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--comprobar",action="store_true",help="Validar sin modificar archivos")
    args=parser.parse_args()
    build()
    files={p for p in root.rglob("*") if p.is_file() and not any(x.startswith(".") for x in p.relative_to(root).parts)}|set(outputs)
    keys={}
    for f in files:
        for name in (f.name,f.relative_to(root).as_posix()):
            keys.setdefault(clean(name),set()).add(f)
            if f.suffix==".md":
                keys.setdefault(clean(name[:-3]),set()).add(f)
    count=0
    for f in sorted(files):
        if f.suffix!=".md":
            continue
        for t in targets(outputs[f] if f in outputs else text(f)):
            if not t:
                continue
            count+=1
            if len(keys.get(clean(t),set()))!=1:
                errors.append(f"Enlace ausente o ambiguo · {f.name} → {t}")
    changes=[f for f,s in outputs.items() if text(f)!=s]
    for f in changes:
        if f.exists() and "Índice automático de [[actualizar.py]]" not in text(f):
            errors.append(f"No se sustituirá un archivo manual · {f.name}")
    if args.comprobar:
        errors.extend(f"Índice desactualizado · {f.name}" for f in changes)
    if errors:
        raise SystemExit("\n".join(errors))
    for f in changes:
        f.write_text(outputs[f],encoding="utf-8")
    print(f"{count} destinos de enlaces comprobados. Índices escritos: {len(changes)}.")
if __name__=="__main__":
    main()
