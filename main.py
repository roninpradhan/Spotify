import os

from flask import Flask, request, redirect, session, url_for, render_template

from spotipy import Spotify
from spotipy.oauth2 import SpotifyOAuth
from spotipy.cache_handler import FlaskSessionCacheHandler


app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(64)

client_id = '0e2bfc1d121641a9bdc97c113443588c'
client_secret = '1fc1aa5233ad4cd98c45faaf636f9dd3'
redirect_url = 'http://127.0.0.1:5000/callback'
scope = 'user-top-read'

cache_handler = FlaskSessionCacheHandler(session)
sp_oauth = SpotifyOAuth(
    client_id=client_id,
    client_secret=client_secret,
    redirect_uri=redirect_url,
    scope=scope,
    cache_handler=cache_handler,
    show_dialog=True
)

sp = Spotify(auth_manager=sp_oauth)

@app.route('/')
def home():
    if not sp_oauth.validate_token(cache_handler.get_cached_token()):
        auth_url = sp_oauth.get_authorize_url()
        return redirect(auth_url)
    return redirect(url_for('get_top_tracks'))


@app.route('/callback')
def callback():
    # exchange the code for an access token using the OAuth helper
    sp_oauth.get_access_token(request.args['code'])
    return redirect(url_for('get_top_tracks'))


@app.route('/get_top_tracks')
def get_top_tracks():
    if not sp_oauth.validate_token(cache_handler.get_cached_token()):
        auth_url = sp_oauth.get_authorize_url()
        return redirect(auth_url)

    # Get time range from query parameter, default to 'long_term' (all time)
    time_range = request.args.get('time_range', 'long_term')
    
    top_track = sp.current_user_top_tracks(limit=10, time_range=time_range)
    top_track_info = []
    for tr in top_track['items']:
        name = tr.get('name')
        artists = ', '.join(a.get('name') for a in tr.get('artists', []))
        popularity = tr.get('popularity', 0)
        top_track_info.append({
            'name': name,
            'artists': artists,
            'popularity': popularity
        })

    return render_template('top_tracks.html', tracks=top_track_info, time_range=time_range)


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)

