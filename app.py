import streamlit as st
import os

st.title("AI YouTube Clipper")

youtube_link = st.text_input("Paste YouTube Link")

if st.button("Generate Clips"):
    st.write("Processing video...")
    st.write("This is where AI clipping would run.")