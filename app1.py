"""
El Camino del Maestro - Liderazgo en 5 minutos (versión juego)
4 escenas con personajes + duelo de 7 pruebas. Pensado para celular.

    pip install flask
    python app.py      ->  http://localhost:5000
"""
import os
from flask import Flask, jsonify, Response

app = Flask(__name__)

DUELO_SEGUNDOS = 180  # tiempo del duelo (cuenta regresiva)
VIDAS = 4             # errores permitidos en el duelo

PERSONAJES = {
    "lin": {"nombre": "Maestro Lin", "han": "林", "rol": "El maestro paciente. Guía con preguntas y ejemplo."},
    "yu": {"nombre": "Xiao Yu", "han": "雨", "rol": "Aspirante a líder. Curiosa y valiente."},
    "hei": {"nombre": "Hei Feng", "han": "風", "rol": "El rival. Cree que se lidera con el cargo."},
}

ESCENAS = [
    {
        "titulo": "¿Qué es el liderazgo?", "sello": "领", "sello_n": "Liderazgo",
        "dialogo": [
            ["hei", "Liderar es dar órdenes. Para eso existe el jefe.", ["lin", "hei"]],
            ["lin", "Un líder hace mucho más que dar órdenes. Presiona cada módulo de información para comprobarlo: son los recuadros que dicen «Presiona».", ["lin", "hei"]],
            ["yu", "Entendido, Maestro. Voy a presionar los 4 módulos, uno por uno.", ["lin", "yu"]],
        ],
        "tipo": "chips",
        "items": [
            {"t": "¿Qué es el liderazgo?", "cuando": "Es la capacidad de guiar, motivar e influir en otras personas.", "ej": "No es mandar ni hacerlo todo solo: es lograr que otros te sigan."},
            {"t": "¿Para qué sirve?", "cuando": "Su propósito principal es alcanzar una meta u objetivo en común.", "ej": "No busca beneficios individuales ni autoridad sobre los demás."},
            {"t": "Motivar al equipo", "cuando": "Un buen líder anima a las personas a realizar sus actividades y valora su esfuerzo.", "ej": "Nunca ignora el esfuerzo ni evita escuchar opiniones."},
            {"t": "Más que dar órdenes", "cuando": "Además de dar órdenes, un buen líder sabe escuchar, comprender y motivar a los demás.", "ej": "Toma decisiones y asume responsabilidades; no trabaja solo."},
        ],
        "clave": "Liderar es guiar, motivar e influir para alcanzar una meta común.",
    },
    {
        "titulo": "Los valores del líder", "sello": "德", "sello_n": "Valores",
        "dialogo": [
            ["yu", "Maestro, ¿qué necesita un líder además de fuerza?", ["lin", "yu"]],
            ["hei", "La fuerza basta. Lo demás sobra.", ["lin", "yu", "hei"]],
            ["lin", "No basta, Hei Feng. Son cuatro valores. Presiona cada módulo de información para abrirlo y leerlo.", ["lin", "yu", "hei"]],
        ],
        "tipo": "chips",
        "items": [
            {"t": "Comunicación", "cuando": "Es importante para expresar ideas y escuchar opiniones. Va en los dos sentidos.", "ej": "El líder no es el único que habla: también pregunta y escucha."},
            {"t": "Empatía", "cuando": "Es comprender los sentimientos y necesidades de otras personas.", "ej": "«Veo que estás agobiado. ¿Cómo te ayudo?»"},
            {"t": "Responsabilidad", "cuando": "Cuando un líder cumple con sus obligaciones, demuestra responsabilidad.", "ej": "Cumple lo que dice y responde por sus actos."},
            {"t": "Honestidad", "cuando": "Ser honesto como líder es actuar con sinceridad y transparencia.", "ej": "Reconoce sus errores y explica sus decisiones. No dice solo lo que otros quieren oír."},
        ],
        "clave": "Comunicación, empatía, responsabilidad y honestidad sostienen a un líder.",
    },
    {
        "titulo": "Estilos de liderazgo", "sello": "式", "sello_n": "Estilos",
        "dialogo": [
            ["lin", "No todos lideran igual. Existen cuatro estilos principales.", ["lin", "hei"]],
            ["hei", "El mío es el mejor: yo decido y todos obedecen.", ["lin", "hei"]],
            ["lin", "Eso tiene nombre, Hei Feng. Xiao Yu, presiona cada módulo de información para conocer cada estilo.", ["lin", "yu", "hei"]],
        ],
        "tipo": "chips",
        "items": [
            {"t": "Autocrático", "cuando": "El líder decide sin preguntar al equipo. Controla y da las órdenes.", "ej": "«Se hará así porque yo lo decidí.»"},
            {"t": "Democrático", "cuando": "Los integrantes participan y dan sus opiniones antes de decidir.", "ej": "«¿Qué opinan? Decidamos juntos.»"},
            {"t": "Liberal", "cuando": "El equipo tiene libertad para tomar decisiones y organizarse.", "ej": "«Ustedes saben cómo hacerlo. Organícense y me avisan.»"},
            {"t": "Transformacional", "cuando": "Su objetivo es inspirar y motivar al equipo para mejorar y crecer.", "ej": "«Sé que pueden llegar más lejos y yo los acompaño.»"},
        ],
        "clave": "Autocrático decide solo, democrático consulta, liberal da libertad y transformacional inspira.",
    },
    {
        "titulo": "Quien manda y quien lidera", "sello": "信", "sello_n": "Confianza",
        "dialogo": [
            ["yu", "Maestro, ¿en qué se nota la diferencia entre quien solo manda y quien lidera?", ["lin", "yu"]],
            ["hei", "Yo mando y listo. Eso funciona.", ["lin", "yu", "hei"]],
            ["lin", "Compáralos tú misma. Presiona los dos botones de arriba, «Solo da órdenes» y «Líder completo», para ver la diferencia.", ["lin", "yu"]],
        ],
        "tipo": "toggle", "roles": ["Solo da órdenes", "Líder completo"],
        "filas": [
            ["Con las ideas del grupo", "Las ignora", "Escucha y comprende"],
            ["Para motivar", "Exige más trabajo", "Anima y valora el esfuerzo"],
            ["Con sus errores", "Los oculta", "Actúa con sinceridad y transparencia"],
            ["Su meta", "La suya", "Una meta en común"],
        ],
        "clave": "Un buen líder, además de dar órdenes, sabe escuchar, comprender y motivar.",
    },
    {
        "titulo": "Identifica el estilo", "sello": "练", "sello_n": "Práctica",
        "dialogo": [
            ["lin", "Una última prueba antes del duelo: reconocer los estilos.", ["lin", "hei"]],
            ["hei", "Eso es fácil. Pregúntame a mí.", ["lin", "hei"]],
            ["lin", "Veamos qué ha aprendido Xiao Yu. Presiona la respuesta que creas correcta.", ["lin", "yu"]],
        ],
        "tipo": "elige",
        "pregunta": "Una líder reúne al grupo, escucha las opiniones de todos y decide junto con ellos. ¿Qué estilo usa?",
        "opciones": [
            {"t": "Autocrático", "ok": False, "why": "El autocrático decide sin preguntar al equipo."},
            {"t": "Democrático", "ok": True, "why": "En el democrático los integrantes participan y dan sus opiniones."},
            {"t": "Liberal", "ok": False, "why": "En el liberal el equipo decide y se organiza solo, sin que el líder dirija la decisión."},
        ],
        "clave": "Si el grupo participa y opina en la decisión, el estilo es democrático.",
    },
]

# Preguntas del examen (el orden de preguntas y de opciones se mezcla en cada partida).
# "c" es el índice de la respuesta correcta tal como aparece en el examen (A=0, B=1, C=2, D=3).
PREGUNTAS = [
    {"w": "hei", "q": "¿Qué es el liderazgo?",
     "o": ["La capacidad de trabajar sin ayuda.", "La capacidad de guiar, motivar e influir en otras personas.", "La habilidad de dar órdenes a los demás.", "La capacidad de realizar todas las actividades solo."],
     "c": 1, "e": "Liderar es guiar, motivar e influir. No es dar órdenes ni trabajar solo."},
    {"w": "lin", "q": "¿Cuál es el principal propósito del liderazgo?",
     "o": ["Conseguir beneficios individuales.", "Tener autoridad sobre los demás.", "Alcanzar una meta u objetivo en común.", "Evitar trabajar en equipo."],
     "c": 2, "e": "El liderazgo existe para alcanzar una meta u objetivo en común."},
    {"w": "yu", "q": "¿Qué debe hacer un buen líder para motivar a su equipo?",
     "o": ["Ignorar sus esfuerzos.", "Animarlos a realizar sus actividades.", "Darles más trabajo.", "Evitar escuchar sus opiniones."],
     "c": 1, "e": "Motivar es animar a las personas y valorar su esfuerzo."},
    {"w": "hei", "q": "¿Por qué es importante la comunicación en el liderazgo?",
     "o": ["Para evitar que los demás participen.", "Para que solamente el líder pueda hablar.", "Para expresar ideas y escuchar opiniones.", "Para terminar las actividades rápidamente."],
     "c": 2, "e": "La comunicación va en dos sentidos: expresar ideas y escuchar opiniones."},
    {"w": "lin", "q": "¿Qué significa tener empatía?",
     "o": ["Comprender los sentimientos y necesidades de otras personas.", "Pensar solamente en uno mismo.", "Imponer nuestras ideas.", "Evitar relacionarse con los demás."],
     "c": 0, "e": "Empatía es comprender los sentimientos y necesidades de los demás."},
    {"w": "yu", "q": "¿Qué demuestra un líder cuando cumple con sus obligaciones?",
     "o": ["Confianza.", "Responsabilidad.", "Motivación.", "Creatividad."],
     "c": 1, "e": "Cumplir con las obligaciones es señal de responsabilidad."},
    {"w": "hei", "q": "¿Qué significa ser honesto como líder?",
     "o": ["Ocultar los errores.", "Decir solamente lo que los demás quieren escuchar.", "Actuar con sinceridad y transparencia.", "Evitar dar explicaciones."],
     "c": 2, "e": "La honestidad es actuar con sinceridad y transparencia."},
    {"w": "lin", "q": "¿Qué líder decide sin preguntar al equipo?",
     "o": ["Democrático.", "Liberal.", "Transformacional.", "Autocrático."],
     "c": 3, "e": "El autocrático decide solo, sin consultar al equipo."},
    {"w": "yu", "q": "¿Qué caracteriza al liderazgo democrático?",
     "o": ["El líder toma todas las decisiones solo.", "Los integrantes participan y dan sus opiniones.", "Nadie tiene responsabilidades.", "El líder no escucha a su equipo."],
     "c": 1, "e": "En el democrático el equipo participa y da su opinión."},
    {"w": "hei", "q": "¿Qué sucede en el liderazgo liberal?",
     "o": ["El líder controla cada actividad.", "El equipo tiene libertad para tomar decisiones y organizarse.", "El líder impone todas las reglas.", "Nadie puede expresar sus ideas."],
     "c": 1, "e": "En el liberal el equipo tiene libertad para decidir y organizarse."},
    {"w": "lin", "q": "¿Cuál es el objetivo del liderazgo transformacional?",
     "o": ["Mantener siempre las mismas ideas.", "Evitar los cambios.", "Inspirar y motivar al equipo para mejorar y crecer.", "Controlar todas las actividades."],
     "c": 2, "e": "El transformacional inspira y motiva al equipo para mejorar y crecer."},
    {"w": "hei", "q": "Duelo final: ¿qué hace un buen líder además de dar órdenes?",
     "o": ["Sabe escuchar, comprender y motivar a los demás.", "Nunca toma decisiones.", "Evita tener responsabilidades.", "Trabaja sin ayuda de nadie."],
     "c": 0, "e": "Un buen líder además escucha, comprende y motiva."},
]


@app.get("/api/contenido")
def contenido():
    r = jsonify(personajes=PERSONAJES, escenas=ESCENAS, preguntas=PREGUNTAS,
                config={"duelo_segundos": DUELO_SEGUNDOS, "vidas": VIDAS})
    r.headers["Cache-Control"] = "public, max-age=300"
    return r


@app.get("/salud")
def salud():
    return "ok"


@app.get("/")
def index():
    r = Response(PAGE, mimetype="text/html")
    r.headers["Cache-Control"] = "public, max-age=300"
    return r


PAGE = r"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#121418">
<title>El Camino del Maestro</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=Figtree:wght@400;500;600&family=Ma+Shan+Zheng&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#121418; --panel:#1C2026; --panel2:#262B33; --line:#323842;
  --text:#ECE8E1; --muted:#9AA3AD; --jade:#4DB89A; --seal:#E04A36; --gold:#E8B64A;
  --display:"Bricolage Grotesque","Trebuchet MS",system-ui,sans-serif;
  --body:"Figtree",system-ui,-apple-system,"Segoe UI",sans-serif;
  --brush:"Ma Shan Zheng","KaiTi","STKaiti",serif;
}
*{box-sizing:border-box;margin:0;-webkit-tap-highlight-color:transparent}
html,body{height:100%}
body{background:#0B0D10;color:var(--text);font:400 17px/1.55 var(--body);display:flex;justify-content:center}
#app{width:100%;max-width:480px;min-height:100%;display:flex;flex-direction:column;background:var(--bg);padding-top:env(safe-area-inset-top,0)}
button{font:inherit;color:inherit;cursor:pointer;border:0;background:none}
:focus-visible{outline:3px solid var(--gold);outline-offset:2px}

/* barra de estado */
.hud{display:flex;align-items:center;justify-content:space-between;padding:12px 18px 0;font-weight:600;font-size:15px}
.hud .rank{color:var(--gold)}
.hud .xp{font-family:var(--display);font-variant-numeric:tabular-nums}
.path{display:flex;gap:3px;padding:10px 18px 0}
.path i{flex:1;height:5px;border-radius:3px;background:var(--line);transition:background .3s}
.path i.on{background:var(--jade)}.path i.now{background:var(--gold)}.path i.gap{flex:0 0 10px;background:none}

main{flex:1;padding:20px 18px 28px;display:flex;flex-direction:column}
h1{font:800 40px/1.02 var(--display);letter-spacing:-.02em}
h2{font:800 27px/1.1 var(--display);letter-spacing:-.015em;margin-bottom:8px}
.sub{color:var(--muted);margin-bottom:18px}

/* portada */
.cover{text-align:center;padding-top:6px}
.cover .tao{font:400 120px/1 var(--brush);color:var(--seal);margin:8px 0 0;text-shadow:0 0 40px rgba(224,74,54,.35)}
.cover h1{margin-bottom:10px}
.cast{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:20px 0 24px}
.cast div{background:var(--panel);border-radius:16px;padding:10px 6px 12px;font-size:14px;font-weight:600}
.cast small{display:block;color:var(--muted);font-weight:400;font-size:12px}

.btn{display:block;width:100%;padding:15px 18px;border-radius:14px;background:var(--jade);color:#0B1512;font-weight:600;text-align:center;transition:transform .12s}
.btn:active{transform:scale(.97)}
.btn.red{background:var(--seal);color:#fff}
.btn.ghost{background:none;border:2px solid var(--line);color:var(--text);margin-top:10px}
.btn[disabled]{opacity:.3;pointer-events:none}
.push{margin-top:auto;padding-top:18px}

/* escena de diálogo */
.stage{display:flex;flex-direction:column;align-items:center;gap:14px;margin-top:6px}
.bubble{position:relative;width:100%;background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:16px 18px 18px;min-height:128px}
.bubble::before{content:"";position:absolute;top:-9px;left:calc(var(--ax,50%) - 9px);transition:left .5s;width:18px;height:18px;background:var(--panel);border-left:1px solid var(--line);border-top:1px solid var(--line);transform:rotate(45deg)}
.who{font:800 15px var(--display);color:var(--gold);margin-bottom:4px}
.who span{font-family:var(--brush);font-weight:400;margin-left:6px;color:var(--muted)}
.tap{color:var(--muted);font-size:13px;margin-top:10px;text-align:right}
.scene-title{text-align:center;color:var(--muted);font-weight:500;margin-bottom:6px;font-size:15px}

/* dojo */
.dojo{position:relative;height:clamp(290px,46vh,380px);border-radius:18px;overflow:hidden;border:1px solid var(--line);flex:none;margin-bottom:14px}
.dojo .bg{position:absolute;inset:0;width:100%;height:100%}
.plaque{position:absolute;top:10px;left:10px;z-index:3;background:rgba(18,20,24,.78);padding:4px 11px;border-radius:8px;border-left:3px solid var(--seal);color:var(--gold);font:600 13px var(--body)}
.actor{position:absolute;bottom:4%;height:66%;aspect-ratio:1/2;transform:translateX(-50%);transition:left .85s cubic-bezier(.4,.1,.2,1),opacity .5s,filter .3s}
.actor.off{opacity:0;pointer-events:none}
.actor.quiet{filter:brightness(.6) saturate(.7)}
.actor.talk{z-index:2}
.actor.talk svg{animation:nod 1.3s ease-in-out infinite}
.actor.moving svg{animation:walk .4s ease-in-out 2}
@keyframes nod{50%{transform:translateY(-3px)}}
@keyframes walk{50%{transform:translateY(-7px)}}
.bubble{min-height:104px}
.bubble .who{min-height:20px}

/* componentes de lección */
.seg{display:grid;grid-template-columns:1fr 1fr;background:var(--panel);padding:4px;border-radius:14px;margin-bottom:14px}
.seg button{padding:11px;border-radius:11px;font-weight:600;color:var(--muted);transition:all .2s}
.seg button.on{background:var(--jade);color:#0B1512}
.rows{background:var(--panel);border-radius:16px}
.row{padding:13px 16px;border-bottom:1px solid var(--line)}.row:last-child{border:0}
.row small{display:block;color:var(--muted);font-size:14px}
.row strong{font:600 19px/1.3 var(--display)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}
.chips button{padding:10px 16px;border-radius:99px;border:2px solid var(--jade);font-weight:600;color:var(--jade);transition:all .2s}
.chips button.on{background:var(--jade);color:#0B1512}
.card{background:var(--panel);border-radius:16px;padding:18px}
.card h3{font:800 22px var(--display);margin-bottom:6px}
.card .ej{margin-top:12px;padding:12px 14px;background:var(--panel2);border-radius:10px;font-style:italic}
.hint{color:var(--muted);font-size:15px;text-align:center}
.acc{background:var(--panel);border-radius:16px;margin-bottom:10px;overflow:hidden}
.acc button{width:100%;display:flex;align-items:center;gap:14px;padding:15px 16px;text-align:left;font:600 19px var(--display)}
.acc .n{width:32px;height:32px;border-radius:50%;background:var(--panel2);display:grid;place-items:center;font-size:15px;flex:none}
.acc .body{display:none;padding:0 16px 16px 62px;color:var(--muted)}
.acc.open .body{display:block}.acc.open .n{background:var(--gold);color:#1a1405}
.opt{display:block;width:100%;text-align:left;padding:15px 16px;border-radius:14px;border:2px solid var(--line);background:var(--panel);margin-bottom:10px;transition:border-color .2s,background .2s}
.opt:active{transform:scale(.99)}
.opt.ok{border-color:var(--jade);background:#173229}
.opt.bad{border-color:var(--seal);background:#3A1D19}
.opt.dim{opacity:.5}
.why{margin:2px 0 14px;padding:12px 14px;border-radius:12px;background:var(--panel2);font-size:16px}

/* sello ganado */
.clave{margin-top:22px;padding:16px;background:var(--panel);border-radius:16px;display:flex;gap:14px;align-items:center}
.clave p{font:600 18px/1.35 var(--display)}
.clave small{display:block;color:var(--muted);font:500 13px var(--body);margin-bottom:2px}
.seal{flex:none;width:64px;height:64px;border-radius:10px;background:var(--seal);color:#fff;display:grid;place-items:center;font:400 40px/1 var(--brush);transform:rotate(-6deg);box-shadow:inset 0 0 0 3px rgba(255,255,255,.25)}
.seal.stamp{animation:stamp .5s cubic-bezier(.2,1.6,.4,1)}
@keyframes stamp{0%{transform:scale(2.4) rotate(-20deg);opacity:0}100%{transform:scale(1) rotate(-6deg);opacity:1}}
.seal.sm{width:44px;height:44px;font-size:28px;border-radius:8px}
.seal.off{background:var(--panel2);color:var(--line);box-shadow:none}

/* duelo */
.duel{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:10px;margin-bottom:14px}
.side{display:flex;flex-direction:column;align-items:center;gap:6px}
.side.r{align-items:center}
.orbs{display:flex;gap:6px}
.orb{width:14px;height:14px;border-radius:50%;background:var(--jade);box-shadow:0 0 10px rgba(77,184,154,.6);transition:all .3s}
.orb.off{background:var(--panel2);box-shadow:none}
.hbar{width:100%;height:10px;background:var(--panel2);border-radius:5px;overflow:hidden}
.hbar b{display:block;height:100%;background:var(--seal);transition:width .5s}
.vs{font:400 28px var(--brush);color:var(--gold)}
.qrow{display:flex;justify-content:space-between;color:var(--muted);font-weight:600;font-size:15px;margin-bottom:10px}
.clock{font-family:var(--display);font-size:22px;color:var(--text);font-variant-numeric:tabular-nums}
.clock.hot{color:var(--seal);animation:beat .8s infinite}
@keyframes beat{50%{transform:scale(1.15)}}
.tline{height:8px;background:var(--panel2);border-radius:4px;overflow:hidden;margin-bottom:14px}
.tline b{display:block;height:100%;background:var(--gold);border-radius:4px;transition:width .3s linear,background .3s}
.tline b.hot{background:var(--seal)}
.asker{display:flex;gap:12px;align-items:center;margin-bottom:16px}
.q{font:800 23px/1.15 var(--display);letter-spacing:-.01em}
.combo{color:var(--gold);font-weight:600;font-size:14px;min-height:20px;margin-bottom:6px}
.fb{margin:2px 0 12px;padding:12px 14px;border-radius:12px;font-size:16px}
.fb.ok{background:#173229}.fb.bad{background:#3A1D19}
.fb b{color:var(--gold)}

/* final */
.end{text-align:center}
.end .seal{width:96px;height:96px;font-size:62px;margin:6px auto 14px;border-radius:14px}
.score{font:800 64px/1 var(--display);letter-spacing:-.03em}
.score small{font-size:28px;color:var(--muted)}
.seals{display:flex;justify-content:center;gap:10px;margin:14px 0}
.rev{margin:14px 0;display:grid;gap:10px;text-align:left}
.rev div{background:var(--panel);border-radius:12px;padding:12px 14px;font-size:15px}
.rev b{display:block;font-size:16px}
.stats{display:flex;justify-content:center;gap:22px;color:var(--muted);font-weight:600;margin:6px 0 10px}
.stats b{color:var(--text);font-family:var(--display);font-size:20px;margin-right:4px}

.in{animation:in .28s ease-out;display:flex;flex-direction:column;flex:1}
@keyframes in{from{opacity:0;transform:translateY(8px)}}
.shake{animation:shake .35s}
@keyframes shake{25%{transform:translateX(-6px)}75%{transform:translateX(6px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
/* módulos tocables */
.coach{display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:14px;background:#2A2412;border:1px solid #5A4A1C;color:var(--gold);font-weight:600;font-size:15px;line-height:1.3;margin-bottom:16px}
.coach .hand{flex:none;display:grid;animation:tapme 1.2s ease-in-out infinite}
.coach b{margin-left:auto;padding-left:6px;font:800 20px var(--display);color:var(--text)}
.coach.done{background:#173229;border-color:var(--jade);color:var(--jade)}
.coach.done .hand{animation:none}
@keyframes tapme{50%{transform:translateY(-5px) scale(1.1)}}
.acc{border:2px solid var(--line)}
.acc.todo{border-color:#6B5720;animation:glow 1.8s ease-in-out infinite}
.acc.seen{border-color:var(--jade)}
@keyframes glow{50%{box-shadow:0 0 0 5px rgba(232,182,74,.16)}}
.acc .t{flex:1}
.acc .n{flex:none}
.acc.seen .n{background:var(--jade);color:#0B1512}
.acc .pl{flex:none;font:600 13px var(--body);color:var(--gold);background:rgba(232,182,74,.14);padding:4px 11px;border-radius:99px}
.acc .pl::before{content:"Presiona"}
.acc.seen .pl{color:var(--muted);background:none;font-size:24px;line-height:1;padding:0 4px}
.acc.seen .pl::before{content:"+"}
.acc.open .pl::before{content:"−"}
.acc .body .ej{margin-top:10px;padding:10px 12px;background:var(--panel2);border-radius:10px;font-style:italic;color:var(--text)}
.seg button.todo{color:var(--gold);animation:glow2 1.6s ease-in-out infinite}
@keyframes glow2{50%{box-shadow:0 0 0 4px rgba(232,182,74,.4)}}
.clave.lock{opacity:.75}
.clave.lock p{color:var(--muted)}
</style>
</head>
<body>
<div id="app">
  <div class="hud"><span class="rank" id="rank">Aprendiz</span><span class="xp"><span id="xp">0</span> XP</span></div>
  <div class="path" id="path" aria-hidden="true"></div>
  <main id="main"></main>
</div>

<script>
let D, mode='intro', li=0, ls=0, earned=[], xp=0, Qs=[], seen=new Set();
let qi=0, score=0, lives=3, streak=0, answered=false, t0=0, tick=null, secs=0, fails=[], lost=false, left=120, timeout=false, bonus=0;
const $=s=>document.querySelector(s);
let uid=0;

/* ------------------------------------------------ personajes (SVG) */
function av(k,size=120){
  const id='c'+(uid++), skin='#E8C7A3', ink='#0C0C0E';
  const bg={lin:'#7C8F88',yu:'#3C8A75',hei:'#9B3B2E'}[k];
  const sash={lin:'#D9D9D9',yu:'#4DB89A',hei:'#E04A36'}[k];
  const hair=k==='lin'?'#DCDCDC':'#141414';
  let x=`<svg width="${size}" height="${size}" viewBox="0 0 100 100" role="img" aria-label="${D.personajes[k].nombre}">
  <defs><clipPath id="${id}"><circle cx="50" cy="50" r="48"/></clipPath></defs>
  <circle cx="50" cy="50" r="48" fill="${bg}"/><g clip-path="url(#${id})">`;
  if(k==='yu') x+=`<path d="M62 22 Q86 28 78 66 Q74 40 60 32Z" fill="${hair}"/>`;
  x+=`<path d="M14 104 L20 74 Q50 60 80 74 L86 104Z" fill="${ink}"/>
  <path d="M50 68 L36 92 M50 68 L64 92" stroke="#3A3E47" stroke-width="2.5" fill="none"/>
  <circle cx="45" cy="80" r="1.8" fill="${sash}"/><circle cx="45" cy="88" r="1.8" fill="${sash}"/>
  <rect x="14" y="94" width="72" height="7" fill="${sash}"/>
  <rect x="44" y="58" width="12" height="12" fill="${skin}"/>
  <ellipse cx="50" cy="42" rx="16" ry="18" fill="${skin}"/>
  <path d="M34 40 Q33 20 50 20 Q67 20 66 40 Q58 29 50 30 Q42 29 34 40Z" fill="${hair}"/>
  <circle cx="50" cy="16" r="6" fill="${hair}"/>`;
  if(k==='hei') x+=`<path d="M33 33 Q50 26 67 33 L67 38 Q50 32 33 38Z" fill="#E04A36"/><path d="M66 35 L78 40 L66 42Z" fill="#E04A36"/>`;
  x+=`<circle cx="43" cy="44" r="2" fill="#1a1a1a"/><circle cx="57" cy="44" r="2" fill="#1a1a1a"/>`;
  if(k==='hei') x+=`<path d="M38 39 L47 41 M62 39 L53 41" stroke="#1a1a1a" stroke-width="2" stroke-linecap="round"/><path d="M44 53 Q51 51 57 54" stroke="#7a3b2e" stroke-width="2" fill="none" stroke-linecap="round"/>`;
  else x+=`<path d="M39 39 Q43 37 47 39 M53 39 Q57 37 61 39" stroke="#1a1a1a" stroke-width="1.6" fill="none" stroke-linecap="round"/><path d="M44 52 Q50 57 56 52" stroke="#7a3b2e" stroke-width="2" fill="none" stroke-linecap="round"/>`;
  if(k==='lin') x=x.replace('<path d="M44 52 Q50 57 56 52"','<path d="M46 53 Q50 55 54 53"')+`<path d="M35 52 Q50 98 65 52 Q50 62 35 52Z" fill="#EDEDED"/><path d="M40 51 Q45 54 50 53 Q55 54 60 51" stroke="#EDEDED" stroke-width="3" fill="none"/>`;
  return x+`</g></svg>`;
}
function face(k){
  const skin='#E8C7A3',hair=k==='lin'?'#DCDCDC':'#141414';
  let x=`<ellipse cx="50" cy="42" rx="16" ry="18" fill="${skin}"/>
  <path d="M34 40 Q33 20 50 20 Q67 20 66 40 Q58 29 50 30 Q42 29 34 40Z" fill="${hair}"/><circle cx="50" cy="16" r="6" fill="${hair}"/>`;
  if(k==='hei')x+=`<path d="M33 33 Q50 26 67 33 L67 38 Q50 32 33 38Z" fill="#E04A36"/><path d="M66 35 L78 40 L66 42Z" fill="#E04A36"/>`;
  x+=`<circle cx="43" cy="44" r="2" fill="#1a1a1a"/><circle cx="57" cy="44" r="2" fill="#1a1a1a"/>`;
  x+=k==='hei'
    ?`<path d="M38 39 L47 41 M62 39 L53 41" stroke="#1a1a1a" stroke-width="2" stroke-linecap="round"/><path d="M44 53 Q51 51 57 54" stroke="#7a3b2e" stroke-width="2" fill="none" stroke-linecap="round"/>`
    :`<path d="M39 39 Q43 37 47 39 M53 39 Q57 37 61 39" stroke="#1a1a1a" stroke-width="1.6" fill="none" stroke-linecap="round"/><path d="${k==='lin'?'M46 53 Q50 55 54 53':'M44 52 Q50 57 56 52'}" stroke="#7a3b2e" stroke-width="2" fill="none" stroke-linecap="round"/>`;
  if(k==='lin')x+=`<path d="M35 52 Q50 98 65 52 Q50 62 35 52Z" fill="#EDEDED"/><path d="M40 51 Q45 54 50 53 Q55 54 60 51" stroke="#EDEDED" stroke-width="3" fill="none"/>`;
  return x;
}
function avf(k){
  const ink='#101114',fold='#3A3E47',skin='#E8C7A3',sash={lin:'#D9D9D9',yu:'#4DB89A',hei:'#E04A36'}[k];
  const sl=`fill="${ink}" stroke="${fold}" stroke-width="1.5"`;
  let s=`<svg viewBox="0 0 100 200" width="100%" height="100%" role="img" aria-label="${nm(k)}"><ellipse cx="50" cy="191" rx="32" ry="5" fill="#000" opacity=".4"/>`;
  if(k==='yu')s+=`<path d="M60 14 Q92 22 82 78 Q78 42 58 26Z" fill="#141414"/>`;
  if(k==='lin')s+=`<path d="M90 56 V190" stroke="#8A6A45" stroke-width="3.5" stroke-linecap="round"/>`;
  s+=`<path d="M33 116 L49 116 L48 184 L30 184Z" ${sl}/><path d="M51 116 L67 116 L70 184 L52 184Z" ${sl}/>
  <path d="M27 184 L48 184 L48 191 L25 191Z" fill="#2A2D33"/><path d="M52 184 L73 184 L75 191 L52 191Z" fill="#2A2D33"/>
  <path d="M26 62 Q50 54 74 62 L72 122 L28 122Z" ${sl}/>
  <rect x="44" y="50" width="12" height="16" fill="${skin}"/>
  <path d="M50 62 L37 98 M50 62 L63 98" stroke="${fold}" stroke-width="2.5" fill="none"/>
  <circle cx="45" cy="80" r="1.8" fill="${sash}"/><circle cx="43" cy="88" r="1.8" fill="${sash}"/>
  <rect x="27" y="106" width="46" height="8" fill="${sash}"/><path d="M52 114 L58 136 L63 134 L58 112Z" fill="${sash}"/>`;
  if(k==='hei')s+=`<path d="M14 70 L84 98 L78 110 L10 82Z" ${sl}/><path d="M86 70 L16 98 L22 110 L90 82Z" ${sl}/><circle cx="84" cy="103" r="5" fill="${skin}"/><circle cx="16" cy="103" r="5" fill="${skin}"/>`;
  else if(k==='yu')s+=`<path d="M24 64 L12 74 L34 106 L50 98Z" ${sl}/><path d="M76 64 L88 74 L66 106 L50 98Z" ${sl}/><circle cx="50" cy="98" r="6" fill="${skin}"/>`;
  else s+=`<path d="M26 62 L14 68 L10 114 L24 116 L28 84Z" ${sl}/><circle cx="16" cy="121" r="5" fill="${skin}"/><path d="M74 62 L86 68 L92 108 L78 112 L72 84Z" ${sl}/><circle cx="90" cy="112" r="5" fill="${skin}"/>`;
  return s+`<g transform="translate(0,-6)">${face(k)}</g></svg>`;
}
const DOJO_BG=`<svg class="bg" viewBox="0 0 400 340" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<rect width="400" height="340" fill="#1A1D22"/>
<g fill="#C9C1AE" fill-opacity=".15"><rect x="14" y="30" width="112" height="170"/><rect x="144" y="30" width="112" height="170"/><rect x="274" y="30" width="112" height="170"/></g>
<g stroke="#0F1114" stroke-width="2"><path d="M14 115H386M14 72H386M14 158H386M42 30V200M98 30V200M172 30V200M228 30V200M302 30V200M358 30V200"/></g>
<g fill="#0F1114"><rect y="0" width="400" height="30"/><rect x="0" y="30" width="14" height="170"/><rect x="386" y="30" width="14" height="170"/><rect x="126" y="30" width="18" height="170"/><rect x="256" y="30" width="18" height="170"/></g>
<rect x="176" y="46" width="48" height="118" fill="#D8D0BC"/><rect x="171" y="41" width="58" height="7" rx="3" fill="#5A3E2B"/><rect x="171" y="162" width="58" height="7" rx="3" fill="#5A3E2B"/>
<text x="200" y="128" text-anchor="middle" font-size="64" fill="#E04A36" style="font-family:'Ma Shan Zheng','KaiTi',serif">道</text>
<g><circle cx="62" cy="76" r="46" fill="#E04A36" opacity=".13"/><circle cx="338" cy="76" r="46" fill="#E04A36" opacity=".13"/>
<path d="M62 30V54M338 30V54" stroke="#0F1114" stroke-width="2"/>
<ellipse cx="62" cy="74" rx="15" ry="20" fill="#E04A36"/><ellipse cx="338" cy="74" rx="15" ry="20" fill="#E04A36"/>
<path d="M48 70H76M48 80H76" stroke="#8E2A1D" stroke-width="2"/><path d="M48 70H76M48 80H76" transform="translate(276 0)" stroke="#8E2A1D" stroke-width="2"/></g>
<rect y="200" width="400" height="140" fill="#3A2D25"/><rect y="196" width="400" height="8" fill="#231A15"/>
<g stroke="#281E18" stroke-width="2"><path d="M0 224H400M0 252H400M0 286H400M0 326H400"/></g>
<g stroke="#281E18" stroke-width="1.6" opacity=".85"><path d="M200 204L-120 340M200 204L-20 340M200 204L90 340M200 204L200 340M200 204L310 340M200 204L420 340M200 204L520 340"/></g>
</svg>`;

const nm=k=>D.personajes[k].nombre;
const han=k=>D.personajes[k].han;

/* ------------------------------------------------ estado general */
fetch('/api/contenido').then(r=>r.json()).then(d=>{D=d;Qs=d.preguntas;render()});

function hud(){
  $('#xp').textContent=xp;
  $('#rank').textContent=xp>=150?'Maestro':xp>=50?'Discípulo':'Aprendiz';
  const L=D.escenas.length,Q=Qs.length;let h='';
  for(let i=0;i<L;i++)h+=`<i class="${earned[i]?'on':(mode==='learn'&&i===li)?'now':''}"></i>`;
  h+='<i class="gap"></i>';
  for(let i=0;i<Q;i++)h+=`<i class="${(mode==='end'&&!lost)||i<qi||(i===qi&&answered)?'on':(mode==='quiz'&&i===qi)?'now':''}"></i>`;
  $('#path').innerHTML=h;
}
function render(){
  if(!D)return;
  hud();
  const v={intro,learn,quiz,end}[mode]();
  $('#main').innerHTML='<div class="in">'+v+'</div>';
  window.scrollTo(0,0);
  if(mode==='learn'&&ls<D.escenas[li].dialogo.length)dojoInit();
}
function setMode(m){mode=m;render()}

/* ------------------------------------------------ portada */
function intro(){
  return `<div class="cover">
    <div class="tao" aria-hidden="true">道</div>
    <h1>El Camino<br>del Maestro</h1>
    <p class="sub">Prepárate para tu examen de Liderazgo: 5 escenas para aprender y un duelo de ${D.config.duelo_segundos/60} minutos con las 12 preguntas.</p>
    <div class="cast">${['lin','yu','hei'].map(k=>`<div>${av(k,78)}${nm(k)}<small>${k==='lin'?'maestro':k==='yu'?'compañera':'rival'}</small></div>`).join('')}</div>
  </div>
  <div class="push">
    <button class="btn" onclick="li=0;ls=0;setMode('learn')">Comenzar el camino</button>
    <button class="btn ghost" onclick="startQuiz()">Ir directo al duelo</button>
  </div>`;
}

/* ------------------------------------------------ escenas */
const need=e=>e.tipo==='toggle'?e.roles.length:e.tipo==='elige'?1:e.items.length;
const CHECK='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>';
const HAND='<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 11V5a2 2 0 0 1 4 0v6"/><path d="M13 10.5a2 2 0 0 1 4 .5v3a7 7 0 0 1-7 7h-1a6 6 0 0 1-5-3l-1.5-3a1.6 1.6 0 0 1 2.4-2L9 14"/></svg>';
const PISTA={toggle:'Presiona cada botón para comparar las dos opciones',chips:'Presiona cada módulo de información para abrirlo',pasos:'Presiona cada módulo de información para abrirlo',elige:'Presiona la respuesta que creas correcta'};
function learn(){
  const e=D.escenas[li], last=li===D.escenas.length-1;
  if(ls<e.dialogo.length)return dojoHTML(e);
  const n=need(e), done=!!earned[li];
  seen=new Set(done?[...Array(n).keys()]:(e.tipo==='toggle'?[0]:[]));
  return `<h2>${e.titulo}</h2>
    <div class="coach ${done?'done':''}" id="coach"><span class="hand">${HAND}</span><span id="ctxt">${done?'Repaso: vuelve a abrir lo que quieras':PISTA[e.tipo]}</span><b id="cnt">${seen.size}/${n}</b></div>
    ${VIEW[e.tipo](e)}
    <div class="clave ${done?'':'lock'}" id="clave"><div class="seal ${done?'':'off'}" id="sealb">${e.sello}</div><p><small id="csm">Sello de ${e.sello_n}${done?'':' · bloqueado'}</small><span id="cmsg">${done?e.clave:'Presiona todos los módulos para ganarlo'}</span></p></div>
    <div class="push"><button class="btn" id="nxt" ${done?'':'disabled'} onclick="${last?'startQuiz()':'li++;ls=0;render()'}">${last?'Entrar al duelo':'Siguiente escena'}</button></div>`;
}
const ORDER=['lin','yu','hei'];
function dojoHTML(e){
  const ks=ORDER.filter(k=>e.dialogo.some(l=>l[2].includes(k)));
  return `<div class="dojo" id="dojo">${DOJO_BG}<div class="plaque">${e.titulo}</div>
    ${ks.map(k=>`<div class="actor off" id="a-${k}" style="left:${k==='hei'?'125%':'-25%'}">${avf(k)}</div>`).join('')}</div>
    <div class="bubble" id="bub" onclick="adv()"><div class="who" id="who"></div><div id="txt"></div><div class="tap" id="tap">Toca para seguir</div></div>
    <div class="push"><button class="btn" id="cont" onclick="adv()">Continuar</button></div>`;
}
function dojoInit(){$('#dojo').offsetWidth;place()}
function place(){
  const [sp,txt,pres]=D.escenas[li].dialogo[ls];
  const here=ORDER.filter(k=>pres.includes(k)), n=here.length;
  const xs=n===1?[50]:n===2?[30,70]:[18,50,82];
  ORDER.forEach(k=>{
    const el=document.getElementById('a-'+k);if(!el)return;
    const i=here.indexOf(k), left=i>=0?xs[i]+'%':(k==='hei'?'125%':'-25%');
    if(el.style.left!==left){el.classList.add('moving');setTimeout(()=>el.classList.remove('moving'),800)}
    el.style.left=left;
    el.classList.toggle('off',i<0);
    el.classList.toggle('talk',k===sp);
    el.classList.toggle('quiet',i>=0&&k!==sp);
  });
  $('#bub').style.setProperty('--ax',xs[here.indexOf(sp)]+'%');
  $('#who').innerHTML=`${nm(sp)}<span>${han(sp)}</span>`;
  $('#txt').textContent=txt;
  const fin=ls===D.escenas[li].dialogo.length-1, e=D.escenas[li];
  $('#tap').textContent=fin?'Después verás los módulos para presionar':'Toca para seguir';
  $('#cont').textContent=fin?(e.tipo==='toggle'?'Ir a los botones':e.tipo==='elige'?'Ir a la pregunta':'Ir a los módulos de información'):'Continuar';
}
function adv(){ls++;if(ls>=D.escenas[li].dialogo.length)render();else place()}

const mods=e=>e.items.map((x,i)=>`<div class="acc ${seen.has(i)?'seen':'todo'}" data-m="${i}"><button onclick="openMod(${i},this)"><span class="n">${seen.has(i)?CHECK:i+1}</span><span class="t">${x.t}</span><span class="pl" aria-hidden="true"></span></button><div class="body">${x.cuando||x.d}${x.ej?`<div class="ej">${x.ej}</div>`:''}</div></div>`).join('');
const VIEW={
  toggle(e){return `<div class="seg">${e.roles.map((r,i)=>`<button class="${i===0?'on':''} ${seen.has(i)?'':'todo'}" onclick="setRole(${i},this)">${r}</button>`).join('')}</div><div class="rows" id="rows">${rows(e,0)}</div>`},
  chips:mods, pasos:mods,
  elige(e){return `<p style="font-weight:600;margin-bottom:12px">${e.pregunta}</p>`+e.opciones.map((o,i)=>`<button class="opt" onclick="pick(${i},this)">${o.t}</button>`).join('')+`<div id="why"></div>`}
};
const rows=(e,i)=>e.filas.map(f=>`<div class="row"><small>${f[0]}</small><strong>${f[i+1]}</strong></div>`).join('');
function only(b){b.parentNode.querySelectorAll('button').forEach(x=>x.classList.remove('on'));b.classList.add('on')}
function setRole(i,b){only(b);b.classList.remove('todo');$('#rows').innerHTML=rows(D.escenas[li],i);mark(i)}
function openMod(i,b){b.parentNode.classList.toggle('open');mark(i)}
function pick(i,b){
  const o=D.escenas[li].opciones;
  b.parentNode.querySelectorAll('.opt').forEach((x,k)=>{x.classList.add(o[k].ok?'ok':(k===i?'bad':'dim'));x.disabled=true});
  $('#why').innerHTML=`<div class="why">${o[i].why}</div>`;
  mark(0);
}
function mark(i){
  const e=D.escenas[li], n=need(e);
  seen.add(i);
  const t=document.querySelector(`[data-m="${i}"]`);
  if(t){t.classList.remove('todo');t.classList.add('seen');t.querySelector('.n').innerHTML=CHECK}
  const c=$('#cnt');if(c)c.textContent=Math.min(seen.size,n)+'/'+n;
  const ct=$('#ctxt');if(ct&&!earned[li]&&seen.size<n){const f=n-seen.size;ct.textContent=f===1?'Falta 1 por presionar':'Faltan '+f+' por presionar'}
  if(seen.size>=n&&!earned[li]){
    earned[li]=true;xp+=10;hud();
    $('#coach').classList.add('done');$('#ctxt').textContent='¡Sello conseguido! Ya puedes continuar';
    $('#clave').classList.remove('lock');
    const sl=$('#sealb');sl.classList.remove('off');sl.classList.add('stamp');
    $('#csm').textContent='Sello de '+e.sello_n;$('#cmsg').textContent=e.clave;
    $('#nxt').disabled=false;
  }
}

/* ------------------------------------------------ duelo */
const fmt=s=>Math.floor(s/60)+':'+String(s%60).padStart(2,'0');
function mezclar(src){
  const sh=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
  return sh(src).map(q=>{
    const idx=sh(q.o.map((_,i)=>i));
    return {...q,o:idx.map(i=>q.o[i]),c:idx.indexOf(q.c)};
  });
}
function startQuiz(){
  clearInterval(tick);qi=0;score=0;lives=D.config.vidas;streak=0;answered=false;fails=[];lost=false;timeout=false;bonus=0;Qs=mezclar(D.preguntas);
  const T=D.config.duelo_segundos;left=T;t0=Date.now();
  tick=setInterval(()=>{
    left=Math.max(0,Math.ceil(T-(Date.now()-t0)/1000));
    const c=$('#clock');if(c){c.textContent=fmt(left);c.classList.toggle('hot',left<=30)}
    const b=$('#tbar');if(b){b.style.width=(left/T*100)+'%';b.classList.toggle('hot',left<=30)}
    if(left<=0){
      clearInterval(tick);timeout=true;lost=true;
      for(let i=answered?qi+1:qi;i<Qs.length;i++)fails.push(i);
      setMode('end');
    }
  },250);
  setMode('quiz');
}
function quiz(){
  const Q=Qs[qi], n=Qs.length;
  const orbs=Array.from({length:D.config.vidas},(_,i)=>i).map(i=>`<span class="orb ${i<lives?'':'off'}"></span>`).join('');
  return `<div class="duel">
      <div class="side">${av('yu',64)}<div class="orbs" aria-label="${lives} vidas">${orbs}</div></div>
      <div class="vs" aria-hidden="true">對</div>
      <div class="side r">${av('hei',64)}<div class="hbar" aria-label="Fuerza de Hei Feng"><b style="width:${100-score/n*100}%"></b></div></div>
    </div>
    <div class="qrow"><span>Prueba ${qi+1} de ${n}</span><span class="clock ${left<=30?'hot':''}" id="clock">${fmt(left)}</span></div>
    <div class="tline"><b id="tbar" class="${left<=30?'hot':''}" style="width:${left/D.config.duelo_segundos*100}%"></b></div>
    <div class="asker">${av(Q.w,52)}<div class="q">${Q.q}</div></div>
    <div class="combo" id="combo">${streak>1?'Racha de '+streak+' · bonus de XP':''}</div>
    ${Q.o.map((o,i)=>`<button class="opt" onclick="answer(${i},this)">${o}</button>`).join('')}
    <div id="fb"></div>
    <div class="push"><button class="btn" id="nx" disabled onclick="next()">${qi===n-1?'Ver resultado':'Siguiente prueba'}</button></div>`;
}
function answer(i,b){
  if(answered)return;answered=true;
  const Q=Qs[qi], good=i===Q.c;
  b.parentNode.querySelectorAll('.opt').forEach((x,k)=>{x.classList.add(k===Q.c?'ok':(k===i?'bad':'dim'));x.disabled=true});
  if(good){score++;streak++;xp+=10+Math.min(streak-1,3)*2}
  else{lives--;streak=0;fails.push(qi);document.querySelector('.duel').classList.add('shake')}
  $('#fb').innerHTML=`<div class="fb ${good?'ok':'bad'}"><b>${good?'Maestro Lin: bien hecho.':'Maestro Lin: aprende de esto.'}</b> ${Q.e}</div>`;
  $('#nx').disabled=false;
  if(lives<=0)$('#nx').textContent='Ver resultado';
  document.querySelectorAll('.orb').forEach((o,k)=>o.classList.toggle('off',k>=lives));
  document.querySelector('.hbar b').style.width=(100-score/Qs.length*100)+'%';
  $('#xp').textContent=xp;
  if(lives<=0||qi===Qs.length-1)clearInterval(tick);
}
function next(){
  answered=false;
  if(lives<=0){lost=true;finish();return}
  if(qi<Qs.length-1){qi++;render()}else finish();
}
function finish(){clearInterval(tick);if(!lost){bonus=Math.min(20,Math.floor(left/6));xp+=bonus}setMode('end')}

/* ------------------------------------------------ final */
function end(){
  const n=Qs.length;
  const rank=lost?'Aprendiz':score>=Math.ceil(n*.85)?'Maestro':score>=Math.ceil(n*.6)?'Discípulo':'Aprendiz';
  const who=lost?'hei':'lin';
  const msg=timeout?'Se acabó el tiempo y Hei Feng gana esta ronda. Responde más rápido y vuelve a retarlo.':lost?'Hei Feng gana esta ronda. Repasa las escenas y vuelve a retarlo.'
    :score>=Math.ceil(n*.85)?'Ya piensas como líder. Ahora llévalo a tu día a día.'
    :'Vas por buen camino. Repasa lo que falló y supera tu marca.';
  return `<div class="end">
    <div class="seal ${lost?'off':'stamp'}">${lost?(timeout?'時':'敗'):'勝'}</div>
    <h2>${timeout?'Tiempo agotado':lost?'Duelo perdido':'Duelo ganado'}</h2>
    <div class="score">${score}<small>/${n}</small></div>
    <div class="stats"><span><b>${xp}</b>XP</span><span><b>${fmt(left)}</b>restante</span>${bonus?`<span><b>+${bonus}</b>bonus</span>`:''}</div>
    <div class="who" style="font-size:18px">Rango: ${rank}</div>
    <div class="seals">${D.escenas.map((e,i)=>`<div class="seal sm ${earned[i]?'':'off'}">${e.sello}</div>`).join('')}</div>
    <div class="card" style="display:flex;gap:12px;align-items:center;text-align:left">${av(who,64)}<div><div class="who">${nm(who)}</div>${msg}</div></div>
    ${fails.length?`<div class="rev"><b>${timeout?"Para repasar y sin responder":"Para repasar"}</b>${fails.map(i=>`<div><b>${Qs[i].q}</b>${Qs[i].o[Qs[i].c]}</div>`).join('')}</div>`:''}
  </div>
  <div class="push">
    <button class="btn red" onclick="startQuiz()">Retar de nuevo</button>
    <button class="btn ghost" onclick="li=0;ls=0;setMode('learn')">Repasar escenas</button>
  </div>`;
}
</script>
</body>
</html>
"""

if __name__ == "__main__":
    # Local: python app.py   |   Nube: gunicorn (ver Procfile)
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)),
            debug=os.environ.get("DEBUG") == "1")
