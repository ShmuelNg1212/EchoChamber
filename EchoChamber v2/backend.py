import time
import random
import json
import streamlit as st
import google.generativeai as genai
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

def get_mock_data():
    """Fallback data if keys are missing."""
    time.sleep(1)
    return [
        {"title": "Midnight City", "artist": "M83", "spotify_id": "1eyzqe2QqGZUmfcPZtrIyt"},
        {"title": "Heat Waves", "artist": "Glass Animals", "spotify_id": "02MWAaffLxlfxAUY7c5dvx"},
        {"title": "Blinding Lights", "artist": "The Weeknd", "spotify_id": "0VjIjW4GlUZAMYd2vXMi3b"},
        {"title": "Dreams", "artist": "Fleetwood Mac", "spotify_id": "0ofHAoxe9vBkTCp2UQIavz"},
        {"title": "Good 4 U", "artist": "Olivia Rodrigo", "spotify_id": "4ZtFanR9U6ndgddUvNcjcG"},
    ]

@st.cache_data(ttl=600, show_spinner=False) 
def get_playlist(api_key, sp_client_id, sp_client_secret, vibe_text, tags, intensity, popularity, era_value, _seed=None):
    """
    1. Generates songs using Gemini.
    2. Enriches them with real Spotify IDs using the Spotify API.
    """
    if not api_key:
        st.error("⚠️ Gemini API Key is missing.")
        return get_mock_data()

    # --- STEP 1: GENERATE TEXT LIST (AI) ---
    models_to_try = ['gemini-2.5-flash', 'gemini-1.5-flash', 'gemini-pro']
    genai.configure(api_key=api_key)
    tag_str = ", ".join(tags) if tags else "none"
    
    prompt = f"""
    You are an expert DJ. Create a playlist of 8 songs that perfectly matches this vibe: "{vibe_text}".
    
    **Musical Constraints:**
    - Context Tags: {tag_str}
    - Intensity/Tempo: {intensity} (0.0=Slow/Ambient, 1.0=Fast/High BPM)
    - Popularity: {popularity} (0.0=Deep Cuts/Underground, 1.0=Mainstream Hits)
    - Era/Style Preference: {era_value} (0.0=Old School, 1.0=Modern)

    Return ONLY a raw JSON array (no markdown) where each element is an object with keys:
    - "title": Song title
    - "artist": Artist name
    """
    
    ai_songs = []
    for model_name in models_to_try:
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content(prompt)
            clean_text = response.text.replace("```json", "").replace("```", "").strip()
            ai_songs = json.loads(clean_text)
            break
        except Exception as e:
            print(f"Model {model_name} failed: {e}")
            continue

    if not ai_songs:
        return get_mock_data()

    # --- STEP 2: ENRICH WITH SPOTIFY DATA ---
    if sp_client_id and sp_client_secret:
        try:
            auth_manager = SpotifyClientCredentials(client_id=sp_client_id, client_secret=sp_client_secret)
            sp = spotipy.Spotify(auth_manager=auth_manager)
            
            enriched_playlist = []
            for song in ai_songs:
                # 1. Try Strict Search (Exact Match)
                query = f"track:{song['title']} artist:{song['artist']}"
                results = sp.search(q=query, type='track', limit=1)
                
                # 2. Fuzzy Search Fallback (If strict failed)
                if not results['tracks']['items']:
                    query = f"{song['title']} {song['artist']}" # Removing 'track:' and 'artist:' tags allows fuzzy matching
                    results = sp.search(q=query, type='track', limit=1)
                
                if results['tracks']['items']:
                    track = results['tracks']['items'][0]
                    enriched_playlist.append({
                        "title": song['title'],
                        "artist": song['artist'],
                        "spotify_id": track['id'], 
                        "cover_url": track['album']['images'][0]['url']
                    })
                else:
                    # 3. Total Failure Fallback
                    enriched_playlist.append({
                        "title": song['title'],
                        "artist": song['artist'],
                        "spotify_id": None 
                    })
            return enriched_playlist
            
        except Exception as e:
            print(f"Spotify Connection Failed: {e}")
            return ai_songs
    else:
        return ai_songs