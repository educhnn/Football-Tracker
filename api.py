#SE IMPORTA EL ARCHIVO CONFIG.PY Y LA LIBRERIA REQUESTS
from logging import exception

from config import URL ,HEADERS
import requests

#PETICION DE LA API Y RETORNO DE LOS PARTIDOS
def get_matches(date_from=None, date_to=None):
    params = {}
    if date_from and date_to:
        params["dateFrom"] = date_from
        params["dateTo"] = date_to

        try:
            r = requests.get(URL, headers=HEADERS, params=params)
            if r.status_code != 200:
                print(f"Error al obtener los partidos de la API: {r.status_code}")
                return []


            data = r.json()
            return data.get("matches", [])

        except Exception as e:
            print(f"Excenption al obtener los partidos de la API: {e}")
            return []