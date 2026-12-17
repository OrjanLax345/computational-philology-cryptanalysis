import re, sys, numpy as np
from collections import Counter
from pathlib import Path

BASE = Path(".")
sys.path.insert(0, str(BASE))
from analyze_duran_and_catinat import DURAN_LINES

toks = [int(x) for ln in DURAN_LINES for x in ln.split()]
cnt = Counter(toks)
lm = np.load(BASE / "es16_lm.npz")
logp4 = lm["logp4"]
logp1 = lm["logp1"]

# Carefully verified anchors from R10181 (all confirmed by multiple independent Spanish words!)
KEY = {
    # Nulls (0-ending)
    10: "", 40: "", 60: "", 80: "",
    # A (1..49)
    32: "a", 36: "al", 37: "an", 39: "ar",
    # B (80..99)
    89: "ba", 91: "bi", 92: "bo",
    # C (100..159)
    102: "ci", 103: "co", 104: "cu",
    157: "cion",
    # D (160..199)
    161: "d", 162: "da", 163: "de", 164: "di", 165: "do", 167: "du",
    # E (200..249)
    216: "e", 219: "el", 222: "en", 223: "er", 224: "es",
    # F (250..279)
    263: "fu", 265: "fe", 272: "fal",
    # G (300..319)
    309: "go",
    # L (325..370)
    327: "l", 328: "la", 329: "le", 331: "li", 332: "lo", 369: "los",
    # M (375..410)
    375: "m", 376: "ma", 377: "me", 378: "mi", 379: "mo", 381: "mu", 383: "men",
    # N (412..460)
    422: "n", 424: "ne", 426: "ni",
    # O (470..490)
    473: "o", 477: "on", 481: "os",
    # P (491..540)
    494: "pa", 495: "pe", 498: "pu",
    538: "por",
    # Q (541..548)
    544: "que",
    # R (549..590)
    549: "r", 551: "re", 552: "ra", 574: "reyno", 579: "ri",
    # S (591..645)
    594: "s", 595: "sa", 596: "se", 597: "si", 598: "so", 599: "su",
    618: "sicilia",
    # T (648..705)
    649: "ta", 651: "te", 652: "ti", 653: "to", 654: "tu", 656: "tar",
    683: "todo",
    # U/V/Y (740..780)
    749: "y", 755: "yo",
}

# Build a clean list of Spanish syllables + 18th-c diplomatic words from our Quijote corpus + Genoa keys!
qraw = (BASE / "es16_quijote.txt").read_text(encoding="utf-8").lower()
import unicodedata
qnorm = "".join(c for c in unicodedata.normalize("NFD", qraw) if unicodedata.category(c) != "Mn")
qwords = Counter(re.findall(r"[a-z]{2,14}", qnorm))

# Common Spanish diplomatic vocabulary (1718 War of Quadruple Alliance / Sicily / Genoa)
DIPLO_WORDS = [
    "abril","acaso","acuerdo","adelante","ademas","agua","ahora","al","alberoni","aleman","alemanes","algun","alguna","algunos",
    "aliados","all","alla","allende","alto","amigo","amigos","anio","anos","ante","antes","aprontar","aquel","aquella","aquellos",
    "aqui","arma","armada","armas","armamento","artilleria","asi","asistencia","asistir","asunto","atencion","aun","aunque","austria","aviso","avisos",
    "bajar","balas","barcelona","barcos","bastante","bastimento","bastimentos","batalla","batallon","baxel","baxeles","bien","boca","bombas","breve","buen","buena","bueno","buenos","buques",
    "cabo","cada","cadiz","calidad","cambio","camino","campana","campo","canones","cantidad","capitan","cardenal","cargo","carta","cartas","casa","caso","cataluna","catolico","causa","caudal","caudales","celo","cerca","cerdena","cierto","ciudad","clase","codigo","combate","comercio","comision","como","compania","comprar","comun","comunicar","con","concepto","concierto","condicion","conducir","confianza","conforme","congreso","conocer","conocimiento","conseguir","consejo","consideracion","considerar","consiguiente","consta","constancia","consulado","contar","contiene","continuar","contra","contrario","conveniencia","conveniente","convenir","copia","coronel","correo","correspondencia","corriente","corte","cosa","cosas","costa","credito","cual","cualquier","cuando","cuanto","cuarto","cuenta","cuerpo","cuidado","cumplir","curso","cuyo",
    "d","da","dado","dando","dar","dara","de","debe","deben","deber","debido","decir","declarar","defensa","dejar","del","delante","demas","dentro","derecho","des","descubrir","desde","deseo","despacho","despues","destino","detener","deuda","dia","dias","dice","dicen","dicho","dicha","dichos","diciembre","dieron","diferente","dificultad","diligencia","dinero","dios","direccion","dirigir","dis","disponer","disposicion","dispuesto","distancia","diversos","doblones","don","donde","dos","duda","duque","durante",
    "e","ec","efecto","ejecucion","ejecutar","ejercito","el","ella","ello","ellos","embajada","embajador","embarcacion","embarcaciones","embarcar","embargo","embarque","embiar","embio","empeno","emperador","empleo","empresa","en","encargo","enemigo","enemigos","enero","entender","entero","entonces","entrada","entrar","entre","entrega","entregar","enviar","envio","epoca","era","es","esa","escribir","escrito","escuadra","ese","esfuerzo","eso","espana","espanol","espanoles","especial","espera","esperanza","esperar","espiritu","esta","estado","estados","estan","estar","este","esto","estos","estrecho","europa","evitar","exacto","excelencia","exceso","expedicion","experiencia","expresar","expreso","extraordinario",
    "f","fa","facil","facilidad","falta","faltar","favor","favorable","fe","febrero","fecha","felicidad","felipe","feria","fiar","fiel","fin","firme","flandes","florencia","flota","fondo","fondos","forma","formar","fortaleza","fortificacion","fortuna","frances","franceses","francia","frente","fruto","fue","fuego","fuera","fuerte","fuerza","fuerzas","fundamento","fusil","fusiles",
    "g","ga","gaeta","galera","galeras","ganar","garante","gasto","gastos","general","genero","generos","genova","genoveses","gente","gentes","giro","gobierno","gobernador","gracia","gran","grande","grandes","grano","granos","grimaldo","grueso","guarda","guardar","guerra","gusto",
    "h","ha","haber","habia","habiendo","hablar","hace","hacen","hacer","hacia","hacienda","hallar","halla","han","hara","hasta","hay","haya","he","hecho","hermano","hizo","holanda","holandeses","hombre","hombres","honor","hora","hostilidad","hoy","hubiere","hubiese","hubo",
    "i","ia","idea","iglesia","igual","impedir","imperial","imperiales","imperio","importancia","importante","importar","importe","imposible","in","inclinar","incluso","inconveniente","indias","infante","infanteria","informe","inglaterra","ingles","ingleses","inmediatamente","instancia","instruccion","inteligencia","intencion","intentar","intento","interes","intereses","interior","introducir","invierno","ir","isla","italia","italianos",
    "j","ja","jefe","jefes","jorge","julio","junio","junta","juntamente","juntar","junto","juntos","justicia","justo",
    "l","la","lado","largo","las","le","lede","lejos","letra","letras","levantar","ley","libertad","libre","libranza","licencia","liga","linea","liorna","lista","listo","llegada","llegado","llegar","lleno","llevar","lo","lograr","lombardia","londres","longon","los","luca","luego","lugar","luis","luz",
    "m","ma","madre","madrid","maestro","magestad","mal","mala","mallorca","malo","mando","mandar","manera","manifestar","mano","manos","mantener","mantua","mar","marcha","marchar","marina","mariscal","marques","marzo","mas","materia","mayor","mayores","mayo","me","mediacion","mediante","medida","medidas","medio","medios","mediterraneo","mejor","melazo","memoria","men","menester","menor","menos","mensajero","mente","merced","mes","mesa","meses","mesina","meter","mi","miedo","mientras","mil","milan","milazzo","militar","millon","ministro","ministros","mira","mirar","mismo","misma","mismos","mitad","modo","molines","momento","moneda","monteleon","morir","mostrar","motivo","motivos","mover","movimiento","mucho","mucha","muchos","muerte","muestra","mundo","municion","municiones","muy",
    "n","na","nacion","nada","nadie","napoles","napolitanos","natural","naturaleza","navegacion","navio","navios","necesario","necesidad","necesitar","negociacion","negociado","negociar","negocio","negocios","ni","ningun","ninguna","ninguno","no","noche","nombrar","nombre","norte","nos","nosotros","nota","noticia","noticias","novedad","noviembre","nuestro","nuestra","nuestros","nueva","nuevas","nuevo","nuevos","numero","nunca",
    "o","ob","obedecer","objeto","obligacion","obligar","obra","obrar","observar","obstante","ocasion","ocasiones","occidente","octubre","oculto","ocupar","ocurrir","oficial","oficiales","oficio","oficios","ofrecer","oir","ojo","ol","om","on","operacion","operaciones","opinion","oportuno","oposicion","or","orbitelo","orden","ordenes","ordinario","oriente","oro","os","ot","otro","otra","otros","otras",
    "p","pa","pacto","padecer","padre","paga","pagar","pago","pais","palabra","palacio","palermo","papa","papel","papeles","par","para","parece","parecer","paris","parma","parte","partes","participar","particular","particulares","partida","partido","partir","pasado","pasar","paso","patente","paz","pecho","pedir","peligro","pena","pensamiento","pensar","peor","pequeno","perder","perdida","perfido","permiso","permitir","pero","persona","personas","pesar","peso","pesos","peticion","piamonte","pie","piedra","pieza","piezas","piombino","plan","planta","plata","plaza","plazas","plazo","plenipotenciario","poco","pocos","poder","podra","podran","podria","policia","politica","polvora","ponderar","poner","poniendo","por","porcion","porque","puerto","puertos","portugal","posesion","posible","posicion","posta","potencia","potencias","practica","precaucion","preciso","preferir","preguntar","preliminar","premio","prender","preparar","presa","presencia","presentar","presente","presidio","principe","principio","prisa","prisionero","prisioneros","privado","privilegio","pro","probar","proceder","procurar","producir","profundo","progreso","promesa","prometer","pronto","propio","proponer","proporcion","proposicion","proposito","proteccion","protesta","proveer","providencia","provincia","provision","provisiones","proximo","proyecto","prueba","publico","pueblo","pueda","puede","pueden","puedo","puerta","pues","puesto","punto","puro",
    "q","qua","qual","qualquier","quando","quanto","que","quedar","quedo","querer","quien","quiere","quieren","quiero","quince","quinta","quitar","quiza",
    "r","ra","rama","rapido","raro","razon","razones","real","reales","recelo","recibir","recibido","recibo","recoger","recomendar","reconocer","recordar","recurso","reducir","referido","referir","reflexion","refuerzo","regencia","regimiento","regimientos","regla","regreso","reina","reino","relacion","remedio","remesa","remesas","remision","remitir","remito","rendicion","rendir","renta","reparo","repartir","repetir","replicar","reponer","representacion","representar","republica","requerir","reserva","resguardo","residencia","residir","resistencia","resolucion","resolver","respecto","responder","respuesta","restante","restar","restitucion","resto","resuelto","resulta","resultar","retirar","retiro","reunion","reunir","revelar","rey","reyes","reyno","reynos","ri","rico","riesgo","rigor","rio","ro","roma","romper","ropa","ru","ruido","ruina","rumbo",
    "s","sa","saber","sabido","saboya","sacar","saco","sagrado","sala","salida","salir","salud","salvo","san","sangre","santidad","santo","sardena","satisfaccion","satisfacer","satisfecho","se","sea","sean","secretaria","secretario","secreto","sed","sede","seguido","seguir","segun","segundo","seguridad","seguro","seis","semana","semejante","senado","senal","senalar","senor","senora","senores","senoria","sentido","sentimiento","sentir","separar","septiembre","ser","sera","seran","seria","serie","serio","servicio","servidor","servir","sesenta","setiembre","severo","si","sicilia","sido","siempre","siendo","siete","siglo","siguiente","silencio","silla","sin","sincero","singular","sino","sirva","sirve","sirviendo","sistema","sitio","situacion","soberano","sobra","sobre","socorrer","socorro","socorros","sol","solamente","soldado","soldados","solicitar","solicitud","solo","sombra","someter","son","sospecha","sostener","su","subdito","subir","sublevacion","subsistir","substancia","suceder","suceso","sucesos","suerte","suficiente","sufrir","sujeto","suma","sumo","superior","suplicar","suponer","supremo","supuesto","sur","sus","suspender","suspension","sustancia","sustento","suyo",
    "t","ta","tabla","tad","tal","tales","tambien","tampoco","tan","tanto","tanta","tantos","tar","tardar","tarde","te","temer","temor","temperamento","temprano","tendra","tendran","tener","tenga","tengo","tenia","tenido","teniendo","teniente","tercer","tercero","tercio","termino","terminos","terreno","territorio","tesoro","testigo","ti","tiempo","tiempos","tiene","tienen","tierra","tierras","tiro","titulo","to","tocar","toda","todavia","todas","todo","todos","tomar","tomo","tonelada","torno","torre","toscana","total","totalmente","tra","trabajar","trabajo","traer","trafico","traicion","trance","tranquilidad","transito","transporte","transportes","trata","tratado","tratados","tratar","trato","traves","trece","tregua","treinta","tren","tres","tribunal","trigo","triple","triste","triunfo","tropa","tropas","tu","tubiere","turco","turcos","turin","turno","tuvo","tuyo",
    "u","ul","ultimo","un","una","unas","unico","union","unir","uno","unos","urgente","usar","uso","usted","util","utilidad",
    "v","va","vacio","valer","valiente","valor","van","vapor","vario","varios","vasallo","vasallos","vaso","vaya","ve","veces","vecino","veinte","vela","velas","vencer","vender","venecia","venecianos","venga","venir","venta","ventaja","ver","verano","verdad","verdadero","verde","vergonzoso","vestido","vez","vi","via","viaje","victoria","vida","viejo","viena","viene","vienen","viento","viernes","vigilancia","vigor","villa","vino","violencia","virrey","virtud","visita","vista","visto","vituallas","vivir","viveres","vivo","vo","voluntad","volver","vos","voto","voz","vu","vuelo","vuelta","vuelto","vuestra","vuestro",
    "x","xa","xe","xi","xo","xu","y","ya","yo","z","za","ze","zi","zo","zu","zaragoza"
]
# Add syllables (CV, VC, CVC)
VOWELS = "aeiou"
CONS = "bcdfghjlmnprstvyz"
SYLLS = list(set(
    list("abcdefghijlmnopqrstuvxyz")
    + [c+v for c in CONS for v in VOWELS]
    + [v+c for v in VOWELS for c in "lmnrsdbcptx"]
    + ["qua","que","qui","quo","bra","bre","bri","bro","bru","cra","cre","cri","cro","cru",
       "dra","dre","dri","dro","dru","fra","fre","fri","fro","fru","gra","gre","gri","gro","gru",
       "pra","pre","pri","pro","pru","tra","tre","tri","tro","tru","pla","ple","pli","plo","plu",
       "bla","ble","bli","blo","blu","cla","cle","cli","clo","clu","fla","fle","fli","flo","flu",
       "lla","lle","lli","llo","llu","cha","che","chi","cho","chu",
       "cion","sion","men","ment","mente","tar","tad","dad","par","por","per","pro","pre","pri",
       "con","com","cor","car","des","dis","del","los","las","les","nos","vos","sus","mas","muy","sin","son","ser","ver","dar","hay","han","fue","van","tan","tal"]
))
ALL_CANDS = sorted(set(DIPLO_WORDS + SYLLS + [w for w, c in qwords.most_common(1200)]))

# Alphabetical letter bounds from our confirmed anchors!
# Each confirmed anchor (num, val) gives strict lower/upper alphabetical bounds!
ANCHOR_BOUNDS = sorted([(k, v) for k, v in KEY.items() if v != "" and k not in {32, 89, 91, 92, 102, 103, 104, 161, 162, 163, 164, 165, 167, 216, 219, 222, 223, 224, 327, 328, 329, 331, 332, 375, 376, 377, 378, 379, 381, 422, 424, 426, 473, 477, 481, 494, 495, 498, 544, 549, 551, 552, 594, 595, 596, 597, 598, 599, 649, 651, 652, 653, 654, 749}])

# Letter ranges (start_num, end_num, allowed_first_letters)
LETTER_RANGES = [
    (1, 79, "ab"),
    (80, 99, "bc"),
    (100, 160, "cd"),
    (161, 199, "de"),
    (200, 250, "ef"),
    (251, 299, "fgh"),
    (300, 326, "ghij"),
    (327, 374, "lm"),
    (375, 415, "mn"),
    (416, 469, "no"),
    (470, 492, "op"),
    (493, 543, "pq"),
    (544, 548, "qr"),
    (549, 593, "rs"),
    (594, 647, "st"),
    (648, 740, "tu"),
    (741, 830, "uvxyz"),
]

def allowed_letters(num):
    for lo, hi, lets in LETTER_RANGES:
        if lo <= num <= hi:
            return lets
    return "abcdefghijklmnopqrstuvwxyz"

# Score candidate word using DIFFERENTIAL log-likelihood (logp4 - baseline -2.6/char) so length doesn't cheat!
BASELINE = -2.45
def score_token_diff(k, val, kmap):
    total = 0.0
    n_grams = 0
    for i, t in enumerate(toks):
        if t != k: continue
        left_str = ""
        for j in range(i-1, max(-1, i-5), -1):
            if toks[j] == k: left_str = val + left_str
            elif toks[j] in kmap: left_str = kmap[toks[j]] + left_str
            else: break
        right_str = ""
        for j in range(i+1, min(len(toks), i+5)):
            if toks[j] == k: right_str = right_str + val
            elif toks[j] in kmap: right_str = right_str + kmap[toks[j]]
            else: break
        span = left_str + val + right_str
        if len(span) >= 4:
            a = np.frombuffer(span.encode("ascii"), dtype=np.uint8) - ord('a')
            v_start = len(left_str)
            v_end = v_start + len(val)
            lo = max(0, v_start - 3)
            hi = min(len(a) - 3, v_end)
            # Only reward boundary 4-grams (crossing left/right edge of val) MORE strongly than pure interior!
            for p in range(lo, hi):
                ix = int(a[p])*17576 + int(a[p+1])*676 + int(a[p+2])*26 + int(a[p+3])
                # Is this 4-gram crossing a boundary?
                crosses = (p < v_start) or (p + 4 > v_end)
                w = 1.5 if crosses else 0.5
                total += w * (float(logp4[ix]) - BASELINE)
                n_grams += w
    return (total, n_grams)

print("=== TOP CANDIDATES FOR ALL UNKNOWN TOKENS (freq >= 2) WITH BOUNDARY-WEIGHTED LM ===")
for k in sorted(cnt):
    if k in KEY or cnt[k] < 2: continue
    al = allowed_letters(k)
    cands = [w for w in ALL_CANDS if w[0] in al]
    scored = []
    for w in cands:
        sc, nw = score_token_diff(k, w, KEY)
        if nw > 0:
            scored.append((sc, sc/nw, w))
    scored.sort(reverse=True)
    top5 = [(w, round(sc, 2)) for sc, avg, w in scored[:6]]
    print(f"  {k:3d} ({cnt[k]:2d}x) [{al}]: {top5}")
