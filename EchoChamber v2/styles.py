import streamlit as st

def apply_custom_css():
    """Injects custom CSS for the Spotify-like dark theme."""
    st.markdown("""
        <style>
        /* Main background adjustments */
        .stApp {
            background-color: #121212;
            color: #FFFFFF;
        }
        
        /* Input fields styling */
        .stTextInput > div > div > input {
            background-color: #282828;
            color: white;
            border: 1px solid #404040;
            border-radius: 12px;
            padding: 12px;
        }
        
        /* Primary Button */
        div.stButton > button[kind="primary"] {
            background-color: #1DB954;
            color: white;
            border-radius: 50px;
            border: none;
            padding: 12px 28px;
            font-weight: bold;
            text-transform: uppercase;
            letter-spacing: 1px;
            transition: all 0.3s ease;
        }
        div.stButton > button[kind="primary"]:hover {
            background-color: #1ed760;
            transform: scale(1.02);
            border: none;
            color: white;
        }
        
        /* Secondary/Regular Buttons (Quick Starts) */
        div.stButton > button:not([kind="primary"]) {
            background-color: #282828;
            color: #b3b3b3;
            border: 1px solid #404040;
        }
        div.stButton > button:not([kind="primary"]):hover {
            background-color: #333333;
            border-color: #1DB954;
            color: white;
        }

        /* Header styling */
        h1 {
            font-family: 'Circular', sans-serif;
            font-weight: 900;
            color: white;
            margin-bottom: 0;
        }
        </style>
    """, unsafe_allow_html=True)