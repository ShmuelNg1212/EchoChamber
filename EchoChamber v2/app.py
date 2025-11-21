import streamlit as st
import styles
import backend
import ui

st.set_page_config(page_title="EchoChamber", page_icon="🎵", layout="wide")
styles.apply_custom_css()

# 1. Get Keys
gemini_key, sp_id, sp_secret = ui.render_sidebar()

# 2. Header
col1, col2 = st.columns([3, 1])
with col1:
    st.title("EchoChamber")
    st.markdown("#### 🤖 Your Personal AI DJ")
with col2:
    st.markdown("""
        <div style="text-align: right; padding-top: 20px;">
            <span style="font-size: 40px;">🎧</span>
        </div>
    """, unsafe_allow_html=True)

# 3. Inputs
with st.container():
    # A. Quick Starts
    quick_vibe = ui.render_quick_starts()
    if quick_vibe: st.session_state.vibe = quick_vibe
    
    if "vibe" not in st.session_state: st.session_state.vibe = ""
    
    # B. Text Input
    vibe = st.text_input(
        "Vibe:", 
        value=st.session_state.vibe, 
        placeholder="A rainy rooftop jazz bar in 1980s New York...",
        help="Describe the atmosphere, setting, or activity. Be descriptive!"
    )
    
    # C. Controls
    st.markdown("<br>", unsafe_allow_html=True)
    col_tags, col_controls = st.columns([3, 2], gap="large")
    
    with col_tags:
        tags = ui.render_tag_selector()
        
    with col_controls:
        intensity, popularity, era = ui.render_advanced_options()
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button(
            "✨ Generate Embeds", 
            type="primary", 
            use_container_width=True,
            help="Generates a new playlist based on your current vibe, tags, and settings."
        ):
            if not gemini_key or not sp_id:
                st.warning("⚠️ Please enter API Keys in the sidebar first.")
            else:
                st.session_state.results = True
                with st.spinner("🤖 AI is curating... 🔍 Spotify is fetching embeds..."):
                    st.session_state.playlist = backend.get_playlist(
                        gemini_key, sp_id, sp_secret, vibe, tags, intensity, popularity, era, _seed=0
                    )

# 4. Results
if st.session_state.get('results'):
    st.divider()
    st.subheader("Your Mix")
    
    # Grid Layout for Embeds
    for song in st.session_state.playlist:
        ui.render_song_card(song)
        
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 Create Another Mix", use_container_width=True):
        # Increment seed manually if needed, or just rerun
        st.rerun()