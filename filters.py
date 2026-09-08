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

    if date is None:
        return lista

    for partido in matches:
        dt_local =  to_local(partido["utcDate"], zona)

        if dt_local.date() == date:
            lista.append(partido)

    return lista

#Transforma una fecha en string a datetime
def date_utc(date_string):
    if not date_string:
        return None
    try:
        return datetime.strptime(date_string, "%Y-%m-%d").date()
    except ValueError:
        try:
            return datetime.fromisoformat(date_string).date()
        except ValueError:
            return None



def hoy(zonedata):
    return datetime.now(zonedata).date()

def tomorrow(zonedata):
    return hoy(zonedata) + timedelta(days=1)