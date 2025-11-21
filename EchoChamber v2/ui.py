import streamlit as st
from urllib.parse import quote

def render_sidebar():
    """Renders sidebar inputs for keys."""
    with st.sidebar:
        st.title("🔌 Connection")
        
        # Keys
        if "GEMINI_API_KEY" in st.secrets:
            st.success("✅ Gemini Key Found")
            gemini_key = st.secrets["GEMINI_API_KEY"]
        else:
            gemini_key = st.text_input(
                "Gemini API Key", 
                type="password",
                help="Required for the AI brain. Get one for free at aistudio.google.com"
            )

        st.divider()
        
        if "SPOTIPY_CLIENT_ID" in st.secrets:
            st.success("✅ Spotify Keys Found")
            sp_id = st.secrets["SPOTIPY_CLIENT_ID"]
            sp_secret = st.secrets["SPOTIPY_CLIENT_SECRET"]
        else:
            st.info("Add Spotify Keys for Embeds")
            sp_id = st.text_input(
                "Spotify Client ID", 
                type="password",
                help="From developer.spotify.com. Required to search for song previews."
            )
            sp_secret = st.text_input(
                "Spotify Client Secret", 
                type="password",
                help="From developer.spotify.com. Required to search for song previews."
            )

        st.divider()
        
        return gemini_key, sp_id, sp_secret

def render_quick_starts():
    """Renders quick-start buttons to populate vibe."""
    st.markdown("##### Need inspiration?", help="Click a button to auto-fill the vibe description.")
    cols = st.columns(4)
    vibe = None
    
    # We use unique keys for buttons to avoid conflicts
    if cols[0].button("☕ Morning Coffee", use_container_width=True):
        vibe = "Peaceful sunday morning coffee shop, acoustic and warm"
    if cols[1].button("💪 Gym Pump", use_container_width=True):
        vibe = "High energy aggressive workout phonk and metal"
    if cols[2].button("🌃 Late Drive", use_container_width=True):
        vibe = "Late night drive through a neon city, synthwave and retrowave"
    if cols[3].button("🧠 Deep Focus", use_container_width=True):
        vibe = "Deep work and coding, ambient and binaural beats"
        
    return vibe

def render_advanced_options():
    """Renders the audio feature sliders in an expander."""
    with st.expander("🎚️ Fine-tune Mix (Tempo, Popularity, Era)", expanded=False):
        c1, c2 = st.columns(2)
        with c1:
            intensity = st.slider("Intensity (BPM)", 0.0, 1.0, 0.5, help="Lower = Slower/Chill, Higher = Faster/Energetic")
        with c2:
            popularity = st.slider("Popularity", 0.0, 1.0, 0.5, help="0.0 = Underground/Niche, 1.0 = Mainstream Hits")
            
        era_value = st.select_slider(
            "Era Preference",
            options=[0.0, 0.25, 0.5, 0.75, 1.0],
            value=0.5,
            format_func=lambda x: {
                0.0: "Old School", 
                0.25: "Retro", 
                0.5: "Mixed", 
                0.75: "Recent", 
                1.0: "Modern"
            }[x],
            help="Steer the AI towards specific time periods or a mix of old and new."
        )
        return intensity, popularity, era_value

def render_tag_selector():
    """Renders the categorized tag selector."""
    st.markdown("##### Select Flavor Tags", help="Select multiple tags to refine the AI's song selection.")
    # Using tabs for cleaner organization
    t1, t2, t3, t4 = st.tabs(["Moods", "Genres", "Activities", "Aesthetics"])
    
    with t1:
        m = st.pills("Mood", ["Happy", "Sad", "Chill", "Energetic", "Dark", "Romantic", "Dreamy", "Melancholic", "Euphoric", "Angry"], selection_mode="multi", key="m")
    with t2:
        g = st.pills("Genre", ["Pop", "Hip Hop", "Rock", "Jazz", "R&B", "Indie", "EDM", "Classical", "Metal", "Country", "K-Pop", "Techno"], selection_mode="multi", key="g")
    with t3:
        a = st.pills("Activity", ["Workout", "Study", "Party", "Drive", "Sleep", "Gaming", "Cooking", "Coding", "Meditation"], selection_mode="multi", key="a")
    with t4:
        s = st.pills("Aesthetics", ["Lo-fi", "Acoustic", "Synthwave", "Cinematic", "Psychedelic", "Minimalist", "Heavy", "Ambient", "Retro", "Futuristic"], selection_mode="multi", key="s")
    
    # Handle None returns if nothing selected
    m = m if m else []
    g = g if g else []
    a = a if a else []
    s = s if s else []
        
    return m + g + a + s

def render_song_card(song):
    """
    Renders a Spotify Embed Widget OR a Smart Fallback Link.
    """
    spotify_id = song.get('spotify_id')
    
    if spotify_id:
        # CASE 1: We found the song -> Render Iframe
        embed_code = f"""
        <iframe 
            style="border-radius:12px" 
            src="https://open.spotify.com/embed/track/{spotify_id}?utm_source=generator" 
            width="100%" 
            height="152" 
            frameBorder="0" 
            allowfullscreen="" 
            allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" 
            loading="lazy">
        </iframe>
        """
        st.markdown(embed_code, unsafe_allow_html=True)
    else:
        # CASE 2: Song Not Found -> Render Clickable Search Card
        search_query = f"{song.get('title', '')} {song.get('artist', '')}"
        spotify_url = f"https://open.spotify.com/search/{quote(search_query)}"
        
        st.markdown(f"""
        <a href="{spotify_url}" target="_blank" class="song-link" title="Click to search for this song on Spotify">
            <div class="song-card" style="border-left: 4px solid #F59E0B;">
                <div class="album-art" style="background: #333;">🔍</div>
                <div style="flex-grow: 1;">
                    <p class="song-title">{song.get('title', 'Unknown')}</p>
                    <p class="song-artist">{song.get('artist', 'Unknown')} (Click to Search)</p>
                </div>
                <div class="play-btn">Open Spotify</div>
            </div>
        </a>
        """, unsafe_allow_html=True)