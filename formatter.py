from filters import to_local


#SE DA EL FORMATO DE GOLES CON NOMBRE DE EQUIPO
def format_score(partido, zonedata):
    gollocal = partido["score"]["fullTime"]["home"]
    golvisita = partido["score"]["fullTime"]["away"]
    estado = match_status(partido["status"])

    #SI EL RESULTADO DE LOS GOLES ES 'None' SE REMPLAZA POR UN TEXTO VACIO
    if gollocal is None:
        gollocal = ""
    if golvisita is None:    
        golvisita = ""

    equipo_local = partido.get("homeTeam", {})
    equipo_visita = partido.get("awayTeam", {})

    nombre_local = equipo_local.get("shortName", "") or "Por definir"
    nombre_visita = equipo_visita.get("shortName", "") or "Por definir"

    return {
    "local": nombre_local,
    "visita": nombre_visita,

    "gollocal": gollocal,
    "golvisita": golvisita,

    "logolocal": equipo_local.get("crest") or "/static/img/default-crest.png",
    "logovisita": equipo_visita.get("crest") or "/static/img/default-crest.png",

    "date": to_local(partido["utcDate"], zonedata).strftime("%d-%b-%y"),
    "time": to_local(partido["utcDate"], zonedata).strftime("%H:%M"),

    "status": estado["text"],
    "status_class": estado["class"]
    }

# SE COMPRUEBA EL ESTADO DE EL PARTIDO
def match_status(status):
    if status in ["LIVE", "IN_PLAY"]:
        return {
            "text": "EN VIVO",
            "class": "status-live"
        }
    elif status == "FINISHED":
        return {
            "text": "FINALIZADO",
            "class": "status-finished"
        }
    elif status == "PAUSED":
        return {
            "text": "DESCANSO",
            "class": "status-paused"
        }
    elif status in ["SCHEDULED", "TIMED"]:
        return {
            "text": "PROGRAMADO",
            "class": "status-timed"
        }
    elif status in ["POSTPONED", "SUSPENDED", "CANCELLED"]:
        return {
            "text": "CANCELADO",
            "class": "status-cancelled"
        }
    
    return {
        "text": "DESCONOCIDO",
        "class": "status-unknow"
    }