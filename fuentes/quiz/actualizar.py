#!/usr/bin/env python3
"""Ensambla quiz/index.html (Módulo 05) desde la plantilla y el banco de preguntas.

  fuentes/quiz/plantilla.html   · motor del quiz (estudio, examen, flashcards, progreso, temario, siglas, exportar)
  fuentes/quiz/banco/*.js       · preguntas, un archivo por grupo de bloques (const Q1..Q4 = [...])
  fuentes/quiz/config.json      · URL del Apps Script y clave (opcional; también se configura desde la app)

Valida cada pregunta con Node (ids únicos, respuesta correcta en rango, "por qué no" para cada distractor).
Uso: python3 fuentes/quiz/actualizar.py
"""
import json, pathlib, subprocess, sys

RAIZ = pathlib.Path(__file__).resolve().parents[2]
F = RAIZ / "fuentes/quiz"

TMAP = {
    "Bases": [0, "BA"], "PA: diagnóstico y gravedad": [1, "PA"], "PA: manejo inicial": [2, "PA"],
    "Complicaciones locales": [3, "PA"], "Recurrente y post-CPRE": [4, "PA"], "PC: diagnóstico": [5, "PC"],
    "PC: dolor, IPE y DM 3c": [6, "PC"], "Autoinmune e IgG4": [7, "PC"], "Quistes e IPMN": [8, "NE"],
    "Adenocarcinoma": [9, "NE"], "TNE y otros sólidos": [10, "NE"],
}

SIG = [
    ["AINE", "Antiinflamatorio no esteroidal"], ["AMS", "Arteria mesentérica superior"], ["ANC", "Colección necrótica aguda"],
    ["APFC", "Colección peripancreática aguda"], ["BISAP", "Bedside Index for Severity in Acute Pancreatitis"],
    ["CNE", "Carcinoma neuroendocrino"], ["CPRE", "Colangiopancreatografía retrógrada endoscópica"],
    ["CPRM", "Colangiopancreatografía por resonancia magnética"], ["CTSI", "Índice de gravedad por tomografía"],
    ["DBC", "Clasificación basada en determinantes"], ["DM 3c", "Diabetes del páncreas exocrino"],
    ["ESWL", "Litotricia extracorpórea por ondas de choque"], ["EUS / endosonografía", "Ultrasonido endoscópico"],
    ["FNB", "Biopsia con aguja fina (núcleo)"], ["HAPS", "Harmless Acute Pancreatitis Score"],
    ["HRS (quistes)", "Estigmas de alto riesgo"], ["ICDC", "Criterios internacionales de consenso de pancreatitis autoinmune"],
    ["IDCP", "Pancreatitis ductocéntrica idiopática (autoinmune tipo 2)"], ["IPE", "Insuficiencia pancreática exocrina"],
    ["IPMN", "Neoplasia mucinosa papilar intraductal"], ["LAMS", "Prótesis metálica de aposición luminal"],
    ["LPSP", "Pancreatitis esclerosante linfoplasmocitaria (autoinmune tipo 1)"], ["LSN", "Límite superior normal"],
    ["MCN", "Neoplasia quística mucinosa"], ["NGS", "Secuenciación de nueva generación"], ["PA", "Pancreatitis aguda"],
    ["PC", "Pancreatitis crónica"], ["PEP", "Pancreatitis post-CPRE"], ["PERT", "Terapia de reemplazo enzimático pancreático"],
    ["SIRS", "Síndrome de respuesta inflamatoria sistémica"], ["TC", "Tomografía computada"],
    ["TNE", "Tumor neuroendocrino"], ["TG", "Triglicéridos"], ["UPC", "Unidad de paciente crítico"],
    ["VMS", "Vena mesentérica superior"], ["WF", "Características preocupantes (worrisome features)"],
    ["WON", "Necrosis encapsulada (walled-off necrosis)"],
]

VALIDA = r"""
const fs=require('fs');const files=process.argv.slice(1);let src=files.map(f=>fs.readFileSync(f,'utf8')).join('\n');
src+='\nmodule.exports=[...Q1,...Q2,...Q3,...Q4,...Q5,...Q6];';const m={exports:{}};new Function('module',src)(m);
const T=JSON.parse(process.env.TMAP);const ids=new Set();const err=[];
for(const q of m.exports){
  if(ids.has(q.id))err.push('id repetido '+q.id);ids.add(q.id);
  for(const k of ['id','b','t','n','md','q','o','c','e','w','p','r'])if(q[k]===undefined)err.push(q.id+': falta '+k);
  if(!['BA','PA','PC','NE'].includes(q.b))err.push(q.id+': bloque '+q.b);
  if(!['R','F','S'].includes(q.n))err.push(q.id+': nivel '+q.n);
  if(!['E','X'].includes(q.md))err.push(q.id+': modo '+q.md);
  if(!T[q.t])err.push(q.id+': tema desconocido '+q.t);else if(T[q.t][1]!==q.b)err.push(q.id+': grupo no coincide con el tema');
  if(!(q.c>=0&&q.c<q.o.length))err.push(q.id+': c fuera de rango');
  const wk=Object.keys(q.w).map(Number);
  if(wk.includes(q.c))err.push(q.id+': w explica la correcta');
  for(let i=0;i<q.o.length;i++)if(i!==q.c&&!wk.includes(i))err.push(q.id+': falta w['+i+']');
}
const by={};m.exports.forEach(q=>{by[q.t]=(by[q.t]||0)+1});
console.log(JSON.stringify({n:m.exports.length,err,by,E:m.exports.filter(q=>q.md==='E').length}));
"""


def main():
    banco = sorted((F / "banco").glob("*.js"))
    import os
    r = subprocess.run(["node", "-e", VALIDA, *map(str, banco)], capture_output=True, text=True,
                       env={**os.environ, "TMAP": json.dumps(TMAP, ensure_ascii=False)})
    if r.returncode:
        sys.exit(r.stderr)
    info = json.loads(r.stdout)
    if info["err"]:
        sys.exit("Errores en el banco:\n  " + "\n  ".join(info["err"]))

    cfg = {"api": "", "token": "pancreas-2026"}
    if (F / "config.json").exists():
        cfg.update(json.loads((F / "config.json").read_text(encoding="utf-8")))

    html = (F / "plantilla.html").read_text(encoding="utf-8")
    datos = "\n".join(p.read_text(encoding="utf-8") for p in banco)
    html = html.replace("<!-- BANCO -->", "<script>\n" + datos + "\n</script>", 1)
    html = html.replace("__N__", str(info["n"]))
    html = html.replace("__API__", cfg["api"]).replace("__TOKEN__", cfg["token"])
    html = html.replace("__TMAP__", json.dumps(TMAP, ensure_ascii=False))
    html = html.replace("__SIG__", json.dumps(SIG, ensure_ascii=False))
    for ph in ("__N__", "__API__", "__TOKEN__", "__TMAP__", "__SIG__", "<!-- BANCO -->"):
        assert ph not in html, ph

    out = RAIZ / "quiz/index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"quiz/index.html: {info['n']} casos ({info['E']} estudio, {info['n']-info['E']} examen) · "
          f"{len(info['by'])} temas · {len(html)//1024} KB · nube: {'configurada' if cfg['api'] else 'sin configurar'}")


if __name__ == "__main__":
    main()
