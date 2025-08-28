import streamlit as st
import random

# Songs database
songs = {
    "happy": [
        "https://youtu.be/kw4tT7SCmaY?feature=shared",
        "https://youtu.be/X4RFNTTUizY?feature=shared"
        "https://www.youtube.com/watch?v=nlcIKh6sBtc"
    ],
    "sad": [
        "https://youtu.be/kp-Bqr1Gtyw?feature=shared",
        "https://youtu.be/x-wCUOYxYH4?feature=shared",
        "https://www.youtube.com/watch?v=DWcJFNrzcBc"
    ],
    "study": [
       "https://youtu.be/GiVxUKbIy0w?feature=shared",
       "https://youtu.be/nHvkz0dPHNM?feature=shared",
        "https://www.youtube.com/watch?v=hHWkxt4qJVM"
    ]
}




# Title
st.title("🎵 Mood-Based Music Recommender 🎵")

# Mood selection
mood = st.selectbox("Choose your mood:", list(songs.keys()))

# Recommend button
if st.button("Recommend Song"):
    choice = random.choice(songs[mood])
    if mood in songs:
        st.success(f"👉 Recommended Song for **{mood.capitalize()}** mood:")
        st.video(choice)  # YouTube video embed
    else:
        st.error("Invalid mood selected.")
