#LIBRERIA DE FECHAS
from datetime import datetime, timedelta

#SE EXTRAE EL HORARIO DE CADA PARTIDO Y SE CONVIERTE EN HORARIO LOCAL
def to_local(utc_string, zona):
    dt = datetime.fromisoformat(utc_string)
    return dt.astimezone(zona) 

#FUNCION PARA FILTRAR PARTIDOS POR FECHA
def filter_by_date(matches, date, zona):
    lista = []

    if isinstance(date,str):
        date = date_utc(date)

    for partido in matches:
        dt_local =  to_local(partido["utcDate"], zona)

        if dt_local.date() == date:
            lista.append(partido)

    return lista

#Transforma una fecha en string a datetime
def date_utc(date_string):
    if date_string == "":
        return ""

    return datetime.fromisoformat(date_string).date()



def hoy(zonedata):
    return datetime.now(zonedata).date()

def tomorrow(zonedata):
    return hoy(zonedata) + timedelta(days=1)