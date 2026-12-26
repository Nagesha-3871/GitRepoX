import streamlit as st
from github import Github
import matplotlib.pyplot as plt
import numpy as np
import io
import imageio
import colorsys
from PIL import Image
import re

# Page config
st.set_page_config(page_title="GitRepox | Universal Visualizer", layout="centered")

st.markdown("""
<style>
    .main {background-color: #0f172a;}
    h1 {color: #38bdf8; font-family: 'Courier New', monospace;}
</style>
""", unsafe_allow_html=True)

st.title("GitRepox")
st.write("Generate a unique 'Data Galaxy' visual from a public GitHub repository.")

username = st.text_input("GitHub Username", placeholder="e.g., Nagesha-3871")
repo_name = st.text_input("Repository Name", placeholder="e.g., AeigisSBOM")

def get_repo_content(user, repo):
    try:
        g = Github()
        r = g.get_repo(f"{user}/{repo}")
        readme_text = ""
        try:
            readme_file = r.get_readme()
            readme_text = readme_file.decoded_content.decode('utf-8')
        except:
            readme_text = f"{r.name} {r.description}"
            
        return {
            "name": r.name, 
            "stars": r.stargazers_count, 
            "forks": r.forks_count, 
            "language": r.language,
            "text": readme_text
        }
    except Exception as e:
        if "404" in str(e): return "NOT_FOUND"
        return str(e)

def hsl_to_rgb(h, s, l):
    r, g, b = colorsys.hls_to_rgb(h / 360.0, l / 100.0, s / 100.0)
    return (r, g, b)

def extract_keywords(text):
    words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    sorted_words = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:15]
    return sorted_words

def create_galaxy_frame(data, frame_num):
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.set_facecolor('#0f172a')
    fig.patch.set_facecolor('#0f172a')
    
    keywords = extract_keywords(data['text'])
    if not keywords:
        keywords = [("code", 1), ("project", 1), ("github", 1)]

    num_points = len(keywords)
    angles = np.linspace(0, 2 * np.pi, num_points, endpoint=False)
    
    # Animate rotation
    rotation = frame_num * 0.1
    x = np.cos(angles + rotation) * np.array([k[1] for k in keywords])
    y = np.sin(angles + rotation) * np.array([k[1] for k in keywords])
    
    colors = [hsl_to_rgb((i * 20 + frame_num * 5) % 360, 80, 60) for i in range(num_points)]
    
    ax.scatter(x, y, c=colors, s=100, alpha=0.8)
    
    for i, (word, _) in enumerate(keywords):
        ax.text(x[i]*1.1, y[i]*1.1, word, ha='center', va='center', fontsize=9, color='white')
        
    ax.set_xlim(-10, 10)
    ax.set_ylim(-10, 10)
    ax.axis('off')
    
    buf = io.BytesIO()
    plt.savefig(buf, format='png', bbox_inches='tight', facecolor='#0f172a')
    buf.seek(0)
    plt.close()
    return buf

if st.button("Generate Unique Visual"):
    if username and repo_name:
        with st.spinner("Analyzing Repository Content..."):
            result = get_repo_content(username, repo_name)
            
        if isinstance(result, dict):
            frames = []
            TARGET_SIZE = (800, 400) # Fixed size for all frames
            
            for i in range(20):
                buf = create_galaxy_frame(result, i)
                img = Image.open(buf).convert('RGBA')
                # RESIZE to ensure all frames are identical in shape
                img_resized = img.resize(TARGET_SIZE, Image.LANCZOS)
                frames.append(np.array(img_resized))
            
            gif_buf = io.BytesIO()
            imageio.mimsave(gif_buf, frames, format='GIF', fps=5, loop=0)
            gif_buf.seek(0)
            
            st.success("Unique 'Data Galaxy' Generated!")
            st.image(gif_buf, caption=f"Keyword Visualization for {repo_name}")
            
            st.download_button(
                label="Download 2D GIF",
                data=gif_buf,
                file_name=f"gitrepox-{repo_name}.gif",
                mime="image/gif"
            )
        elif result == "NOT_FOUND":
            st.error("❌ Repository not found. Ensure it is PUBLIC.")
        else:
            st.error(f"Error: {result}")