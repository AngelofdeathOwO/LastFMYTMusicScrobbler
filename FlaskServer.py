import time
import pylast
from flask import Flask, request

app = Flask(__name__)

# Set up Last.fm credentials
API_KEY = "b4e0b5c9a9c79cd02b1031edd912d697"
API_SECRET = "867825633320317112962faebcc02dc8"
USERNAME = "AngelofdeathUwU"
PASSWORD_HASH = pylast.md5("Overwatch233$")

network = pylast.LastFMNetwork(api_key="b4e0b5c9a9c79cd02b1031edd912d697",
                                api_secret="867825633320317112962faebcc02dc8",
                                username="AngelofdeathUwU",
                                password_hash=PASSWORD_HASH)

@app.route("/scrobble", methods=["POST"])
def scrobble():
    data = request.json
    artist = data.get("artist")
    title = data.get("track")
    
    if artist and title:
        try:
            # Log the scrobble to Last.fm
            network.scrobble(artist=artist, title=title, timestamp=int(time.time()))
            return "Scrobbled", 200
        except Exception as e:
            return f"Error: {str(e)}", 500
    return "Missing data", 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)