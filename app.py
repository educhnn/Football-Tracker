from flask import Flask, render_template, request, session
from api import get_matches
from views import lives_matches, specific_day
from filters import  hoy, tomorrow
from zoneinfo import ZoneInfo
from config import SECRET_KEY

app = Flask(__name__)
app.secret_key = SECRET_KEY

def zonedata():
    zone_user = ZoneInfo(session.get("timezone", "America/Merida"))
    return zone_user

#Creacion de las tres rutas de la web
@app.route("/")
def inicio():

    today = specific_day(zonedata(), hoy(zonedata()), get_matches())
    tom = specific_day(zonedata(),tomorrow(zonedata()),get_matches())
    return render_template("index.html",partidos=today, tom=tom)

@app.route("/search")
def search():

    date_string = request.args.get("date")
    partidos = specific_day(zonedata(),date_string, get_matches())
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
    app.run(host="0.0.0.0", port=80, debug=True)