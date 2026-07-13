#SE IMPORTA EL ARCHIVO CONFIG.PY Y LA LIBRERIA REQUESTS
from config import URL ,HEADERS
import requests

#PETICION DE LA API Y RETORNO DE LOS PARTIDOS
def get_matches():
    r = requests.get(URL, headers=HEADERS)
    data = r.json()
    return data["matches"]