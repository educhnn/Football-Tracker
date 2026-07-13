from dotenv import load_dotenv
import os

load_dotenv()

#URL DE LA API Y LA APIKEY
URL = "https://api.football-data.org/v4/competitions/2000/matches"

HEADERS = {
    'X-Auth-Token': os.getenv("API_KEY")
}

SECRET_KEY = os.getenv("SECRET_KEY")