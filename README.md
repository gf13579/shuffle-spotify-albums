# shuffle-spotify-albums

Simple script to shuffle album playback in Spotify using the Spotify Web API - via [Spotipy](https://spotipy.readthedocs.io/).

## Setup

1. Create an app at https://developer.spotify.com/dashboard.
2. In your app settings, set a Redirect URI (for example: `http://127.0.0.1:8888`).
3. Create a `.env` file with values matching your Spotify app settings:

```dotenv
SPOTIPY_CLIENT_ID=your_client_id
SPOTIPY_CLIENT_SECRET=your_client_secret
SPOTIPY_REDIRECT_URI=http://127.0.0.1:8888
```

If the redirect URI in `.env` does not exactly match the one configured in Spotify, auth will fail.

## Usage

With uv:

```bash
uv run python main.py
```

Or with venv and pip:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```


On first run, a browser window opens for Spotify login/consent.