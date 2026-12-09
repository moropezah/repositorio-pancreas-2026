# Repositorio Páncreas 2026

Material de estudio de enfermedades del páncreas para postgrado de gastroenterología, con el marco chileno declarado donde cambia la conducta.

**Autor:** Dr. Moisés Oropeza — Médico Internista, Residente de Gastroenterología, Universidad de los Andes (Clínica Dávila / Clínica Universidad de los Andes). Santiago de Chile, diciembre 2026. Uso personal de estudio.

**Texto base:** Berger Z, Mancilla C (eds.). *Enfermedades del páncreas. Una visión iberoamericana.* Editorial Iku, 2019. Cada tema se actualizó contra las guías vigentes a diciembre de 2026; cada bloque abre con una tabla "Qué cambió" frente a lo vigente en 2019.

## Contenido

| Módulo | Qué es | Estado |
|---|---|---|
| 01 | **Guía de estudio Páncreas 2026** — 11 bloques. Cada uno abre con "qué cambió" desde 2019, trae algoritmos con fármaco, dosis y criterio de falla, marcadores (idea clave, error frecuente, Chile), cajas de **perlas** por patología (fuente `fuentes/guia/perlas.txt`, modo «Solo perlas») y cierra con caso clínico, flashcards y preguntas con corrección razonada. | 11 / 11 bloques · 19 perlas · 72 flashcards · 44 preguntas |
| 02 | **Consulta rápida** — 24 tarjetas con buscador: diagnóstico y gravedad, etiología, fluidos (WATERFALL), nutrición, CPRE y colecistectomía, hipertrigliceridemia, colecciones, step-up, post-CPRE, idiopática, hiperlipasemia, crónica, dolor, PERT, diabetes 3c, autoinmune, quistes, Kyoto 2024, estudio y tratamiento del adenocarcinoma, paliación, alto riesgo, TNE y cobertura en Chile. En `index.html#rapida`. | Escrito |
| 03 | **Vademécum pancreático** — 50 fármacos en 11 grupos (mecanismo, indicación, dosis, ajustes, respuesta esperada, seguimiento, efectos adversos y acceso en Chile) y 10 líneas de tratamiento por enfermedad. En `index.html#vademecum`. | Escrito |
| 04 | **Calculadoras** — 22: BISAP, SIRS, HAPS, Marshall modificado, Atlanta 2012 y DBC, Ranson, CTSI (Balthazar y Mortele), fluidos WATERFALL, hipertrigliceridemia e insulina, riesgo post-CPRE, Rosemont, Cambridge, TIGAR-O v2, dosis de PERT, ICDC tipo 1, IPMN Kyoto 2024, líquido del quiste, resecabilidad NCCN, TNM AJCC 8, ENDPAC, vigilancia de alto riesgo (CAPS/AGA) y grado OMS 2022 de TNE. Cada una con ficha de uso, ejemplos y clasificación de uso real. En `calc/`. | Escrito |
| 05 | **Quiz Páncreas** — 165 casos propios (15 por bloque) con explicación, por qué no las otras, perla y referencia; estudio y examen cronometrado, flashcards, progreso por tema y exportación (CSV, Anki, JSON, PDF). Sincronización opcional con Google Sheets (`fuentes/quiz/INSTRUCCIONES.md`). En `quiz/`. | Escrito |

### Bloques de la guía

0. **Bases**: anatomía, fisiología, enzimas, imágenes y pruebas de función
1. **Pancreatitis aguda**: diagnóstico, etiología y gravedad (Atlanta 2012, DBC, BISAP)
2. **Pancreatitis aguda**: manejo de las primeras 72 h (WATERFALL, APEC, PONCHO, hipertrigliceridemia)
3. **Complicaciones locales**: colecciones, necrosis infectada y step-up (POINTER, TENSION), conducto desconectado
4. **Recurrente, idiopática y post-CPRE** (SHARP 2026, SVI 2024)
5. **Pancreatitis crónica**: definición mecanística, TIGAR-O v2, Rosemont y Cambridge
6. **Pancreatitis crónica**: dolor (ESCAPE), complicaciones, diabetes 3c e insuficiencia exocrina (UEG 2025)
7. **Pancreatitis autoinmune e IgG4** (ICDC, MITIGATE)
8. **Quistes e IPMN** (Kyoto 2024, comparación con europea, ACG y AGA)
9. **Adenocarcinoma**: estudio, resecabilidad, tratamiento (NCCN v4.2026, RASolute 302), paliación y vigilancia de alto riesgo
10. **Tumores neuroendocrinos y otros sólidos** (OMS 2022, ENETS 2023, NETTER-2)

## Estructura de archivos

```
index.html          · portada (#inicio), consulta rápida (#rapida), vademécum (#vademecum), fuentes (#fuentes)
calc/index.html     · módulo 04, calculadoras (autocontenido; se edita directamente: arreglos CALCS y META)
quiz/index.html     · módulo 05, GENERADO por fuentes/quiz/actualizar.py — no editar a mano
guia-2026.html      · módulo 01, GENERADO por fuentes/guia/actualizar.py — no editar a mano
buscador.js, buscador.css, buscador-indice.json · buscador global (índice GENERADO)
manifest.webmanifest, sw.js, icons/   · app instalable (funciona sin conexión)
fuentes/guia/
  bloques.json      · orden, grupos y estado de los bloques
  bloques/bNN_*.html· un archivo por bloque (empieza con <h2 id="bN">)
  perlas.txt        · cajas de perlas por patología
  estilos.css, extra.css, pwa.css, guia.js · diseño y comportamiento
  actualizar.py     · ensambla guia-2026.html
fuentes/rapida/rapida.html      · contenido del módulo 02
fuentes/vademecum/farmacos.json · datos del módulo 03 (grupos, accesos, fármacos, líneas)
fuentes/repositorio/actualizar.py · inserta 02 y 03 en index.html entre sus marcas
fuentes/quiz/plantilla.html     · motor del quiz
fuentes/quiz/banco/*.js         · preguntas (Q1–Q6)
fuentes/quiz/actualizar.py      · valida el banco con Node y genera quiz/index.html
fuentes/quiz/Code.gs, INSTRUCCIONES.md · conexión con Google Sheets
fuentes/buscador/actualizar.py  · regenera buscador-indice.json
.nojekyll           · evita el procesamiento Jekyll en GitHub Pages
```

## Cómo actualizar

| Cambio | Dónde | Luego |
|---|---|---|
| Escribir o corregir un bloque | `fuentes/guia/bloques/bNN_*.html` (y `bloques.json` si es nuevo) | `python3 fuentes/guia/actualizar.py` |
| Perlas | `fuentes/guia/perlas.txt` | `python3 fuentes/guia/actualizar.py` |
| Consulta rápida o vademécum | `fuentes/rapida/rapida.html` o `fuentes/vademecum/farmacos.json` | `python3 fuentes/repositorio/actualizar.py` |
| Calculadoras | `calc/index.html` (arreglos `CALCS` y `META`) | `python3 fuentes/buscador/actualizar.py` |
| Preguntas del quiz | `fuentes/quiz/banco/*.js` | `python3 fuentes/quiz/actualizar.py` |
| Portada | `index.html` (fuera de las marcas RAPIDA y VADEMECUM) | — |
| Nueva versión de la app | subir la versión de `CACHE` en `sw.js` | — |

Reglas: antes de subir, `git pull --rebase origin main`; agregar solo los archivos del módulo que cambió.

## Publicar en GitHub Pages

1. **Settings → General → Danger Zone → Change visibility → Public** (GitHub Pages gratuito requiere repositorio público).
2. **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main` / `(root)` → Save**.
3. En 1–2 minutos queda en `https://moropezah.github.io/repositorio-pancreas-2026/`.

## Fuentes principales

IAP 2025 (Pancreatology 2025;25:770-814) · ACG 2024 (Am J Gastroenterol 2024;119:419-437) · AGA 2018 y 2020 · Atlanta 2012 · ESGE 2018 y 2020 · AGA 2022 · ASGE 2023 y 2024 · ACG 2020 · UEG 2017 y 2025 · AGA 2023 · ICDC 2011 · consenso de tratamiento de pancreatitis autoinmune 2017 · ACR/EULAR 2019 · Kyoto 2024 · guía europea de quistes 2018 · ACG 2018 · AGA 2015 · NCCN Pancreatic Adenocarcinoma v4.2026 · CAPS 2020 · AJCC 8.ª · ENETS 2023 · OMS 2022. Ensayos citados al final de cada bloque.
