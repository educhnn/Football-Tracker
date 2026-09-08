from flask import Flask, render_template, request, session
from api import get_matches
from views import lives_matches, specific_day
from filters import  hoy, tomorrow
from zoneinfo import ZoneInfo
from config import SECRET_KEY
from datetime import datetime, timedelta

app = Flask(__name__)
app.secret_key = SECRET_KEY

def zonedata():
    zone_user = ZoneInfo(session.get("timezone", "America/Merida"))
    return zone_user

#Creacion de las tres rutas de la web
@app.route("/")
def inicio():
    user_zone = zonedata()
    local_today = hoy(user_zone)
    local_tomorrow = tomorrow(user_zone)

    date_today_str= local_today.strftime("%Y-%m-%d")
    date_tomorrow_str = (local_today + timedelta(days=2)).strftime("%Y-%m-%d")

    matches = get_matches(date_from=date_today_str, date_to=date_tomorrow_str)

    today_matches = specific_day(user_zone, local_today, matches)
    tomorrow_matches = specific_day(user_zone, local_tomorrow, matches)
    return render_template("index.html",partidos=today_matches, tom=tomorrow_matches)

@app.route("/search")
def search():
    date_string = request.args.get("date")

    if date_string:
        date_search = datetime.strptime(date_string, "%Y-%m-%d").date()

        date_from = date_search.strftime("%Y-%m-%d")
        date_to = (date_search + timedelta(days=1)).strftime("%Y-%m-%d")

        matches = get_matches(date_from=date_from, date_to=date_to)
    else:
        matches = []

    partidos = specific_day(zonedata(),date_string, matches)
    return render_template("search.html", partidos=partidos, date_string=date_string)

@app.route("/live")
def vivo():
    partidos = lives_matches(get_matches())
    return render_template("vivo.html", partidos=partidos)

@app.route("/timezone", methods=["POST"])
def timezone():
    data = request.get_json()
    session["timezone"] = data["timezone"]

    return {"ok": True}



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
