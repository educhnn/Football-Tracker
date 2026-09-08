from formatter import format_score, match_status
from filters import filter_by_date


#PARTIDOS DE HOY
def specific_day(zona, date, matches):


    partidos = filter_by_date(matches, date, zona)
    partidos_formateados = []


    for partido in partidos:
        partidos_formateados.append(format_score(partido, zona))
 
    return partidos_formateados
    

#PARTIDOS EN VIVO
def lives_matches(matches):
    lista = []

    if not matches:
        return lista

    for match in matches:
        if match["status"] in ["LIVE","IN_PLAY", "PAUSED"]:
            lista.append(f"{format_score(match, zona)} - {match_status(match["status"])}")
        elif match["status"] in ["FINISHED", "POSTPONED", "SUSPENDED", "CANCELLED", "TIMED","SCHEDULED  "]:
            continue
        else:
            return("No hay ningun partido en vivo")
    return lista

def marcador():
    pass