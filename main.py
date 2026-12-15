from flask import Flask, render_template, request
import urllib.request, urllib.parse, json
app=Flask(__name__)

@app.route("/", methods=["GET", "POST"])

def home ():
    data=None
    error= ""

    if request.method =="POST":
        try:
            city = urllib.parse.quote(request.form["location"])
            url = 'https://photon.komoot.io/api/?q=' + city + "&limit=1"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            result = json.loads(urllib.request.urlopen(req). read())

            if result['features']:
                lon,lat = result["features"][0]["geometry"]["coordinates"]
                data = {"latitude": lat, "lonigtude": lon}
            else:
                error="locatio not found"

        except:
            error = "location not found"
            return render_template("index.html", data=data, error = error)
    if __name__ == "__main__":
        app.run(debug=True, port=8080)

