import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os
from dotenv import load_dotenv
import random

load_dotenv()
SPOTIPY_CLIENT_ID = os.getenv('SPOTIPY_CLIENT_ID')
SPOTIPY_CLIENT_SECRET = os.getenv('SPOTIPY_CLIENT_SECRET')
SPOTIPY_REDIRECT_URI = os.getenv('SPOTIPY_REDIRECT_URI', 'SPOTIPY_REDIRECT_URI')

scope = "user-library-read user-read-playback-state user-modify-playback-state"

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=SPOTIPY_CLIENT_ID,
    client_secret=SPOTIPY_CLIENT_SECRET,
    redirect_uri=SPOTIPY_REDIRECT_URI,
    scope=scope
))

# Get all saved albums
print("Fetching your saved albums...")
albums = []
results = sp.current_user_saved_albums(limit=50)

while results:
    albums.extend(results['items'])
    if results['next']:
        results = sp.next(results)
    else:
        break

if not albums:
    print("No saved albums found!")
    exit()

# Pick a random one
random_album = random.choice(albums)
album = random_album['album']
album_id = album['id']
album_uri = album['uri']
album_name = album['name']
artist_name = album['artists'][0]['name']

print(f"\n🎵 Playing: {album_name} by {artist_name}")

# Try to find an active device
devices = sp.devices()
active_device = None
web_device = None

for device in devices['devices']:
    if device['is_active']:
        active_device = device
        break
    if device['type'] == 'Computer' and 'web' in device['name'].lower():
        web_device = device

# If no active device, try the web player
device_id = None
if active_device:
    device_id = active_device['id']
    print(f"Playing on: {active_device['name']}")
elif web_device:
    device_id = web_device['id']
    print(f"Playing on: {web_device['name']}")

if device_id:
    sp.start_playback(device_id=device_id, context_uri=album_uri)
else:
    # Fallback: open in browser
    print(f"No active device found. Open this link in Spotify web player:")
    print(f"spotify:album:{album_id}")
    print(f"Or visit: https://open.spotify.com/album/{album_id}")


