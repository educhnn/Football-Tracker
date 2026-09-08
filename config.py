from dotenv import load_dotenv
import os

load_dotenv()

#URL DE LA API Y LA APIKEY
URL = f"http://api.football-data.org/v4/matches"
HEADERS = {
    'X-Auth-Token': os.getenv("API_KEY")
}

SECRET_KEY = os.getenv("SECRET_KEY")