import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
import streamlit.components.v1 as components
from PIL import Image

# MUST BE THE FIRST STREAMLIT COMMAND
st.set_page_config(page_title="AI DUGOUT 2026", page_icon="🏏", layout="wide")

# 1. THE CRAZY EFFECT: Emoji Confetti Cannon Logic
def trigger_meme_effect():
    components.html(
        """
        <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.5.1/dist/confetti.browser.min.js"></script>
        <script>
            var end = Date.now() + (3 * 1000);
            var emojis = ['🏏', '🔥', '💀', '📈', '💅', '🚀', '👑'];
            (function frame() {
                confetti({
                    particleCount: 7,
                    angle: 60,
                    spread: 55,
                    origin: { x: 0 },
                    shapes: ['circle'],
                    colors: ['#ff4b4b', '#00f2ff']
                });
                confetti({
                    particleCount: 7,
                    angle: 120,
                    spread: 55,
                    origin: { x: 1 },
                    shapes: ['circle'],
                    colors: ['#ff4b4b', '#00f2ff']
                });
                if (Date.now() < end) {
                    requestAnimationFrame(frame);
                }
            }());
        </script>
        """,
        height=0,
    )
    st.balloons()

# 2. UI STYLING: Neon Glassmorphism
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        color: white;
    }
    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(15px);
        border-radius: 20px;
        padding: 25px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin-bottom: 25px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }
    h1, h2, h3 {
        color: #00f2ff !important;
        font-family: 'Impact', sans-serif;
        text-transform: uppercase;
        letter-spacing: 3px;
        text-shadow: 0 0 10px #00f2ff;
    }
    .stButton>button {
        width: 100%;
        border-radius: 50px;
        height: 3.5em;
        background: linear-gradient(90deg, #ff4b4b, #ff00cc);
        color: white;
        font-weight: bold;
        border: none;
        transition: 0.3s;
        text-transform: uppercase;
    }
    .stButton>button:hover {
        background: white;
        color: #ff4b4b;
        transform: scale(1.05);
        box-shadow: 0 0 20px #ff4b4b;
    }
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
        background-color: rgba(255, 255, 255, 0.07) !important;
        color: white !important;
        border-radius: 10px !important;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Model Logic (Performance Optimized)
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

@st.cache_resource
def load_model():
    genai.configure(api_key=API_KEY)
    # Gemini 2.5 Flash setup with Gen-Z personality
    model = genai.GenerativeModel(
        model_name='gemini-2.5-flash',
        system_instruction=(
            "You are the 'AI Dugout' Chief Vibe Officer for IPL 2026. "
            "Use Gen-Z slang (cooked, rizz, aura, no cap, slay, mid). "
            "Reference 2026: GT is top tier, RCB is hunting for aura. "
            "Keep it savage but expert. You are a tactical genius who finished a bottle of prime."
        )
    )
    return model

model = load_model()

# --- MAIN APP UI ---
st.markdown("<h1>🏏 THE AI DUGOUT 2026</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #00f2ff;'>LIVE FROM KYOTO WEST BLOCK | MAY 13, 2026</p>", unsafe_allow_html=True)

# Sidebar for Context
# Sidebar for REAL-TIME Match Context (IPL 2026: KKR vs RCB)
with st.sidebar:
    st.header("🏆 Live Match Status")
    # Updated for the May 13/14 Raipur Clash
    st.markdown("### **KKR vs RCB**")
    st.info("""
    **KKR:** 178/6 (20.0 Ov)
    **RCB:** 152/3 (16.2 Ov)
    **Target:** 179 (Needed: 27 from 22 balls)
    """)
    
    # Win Probability updated for a tense finish
    st.progress(0.82, text="Win Probability: 82% (RCB is Cooking! 🔥)")
    
    st.divider()
    st.caption("📍 Venue: Raipur (SVNS Stadium)")
    st.caption("⛈️ Status: Post-Rain Delay (Full 20 Overs)")

# FEATURE TABS
tab1, tab2, tab3, tab4 = st.tabs(["🔥 TACTICS", "📈 AURA CHECK", "💀 ROAST", "📸 VISION"])

# TAB 1: TACTICAL BRAINROT
# --- TAB 1: TACTICS ---
with tab1:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    # Feature Header with Icon
    st.markdown("### 📋 THE STRATEGY ROOM")
    st.info("""
    **What is this?** A real-time tactical coach that analyzes match situations.  
    **How to use:** Type in a specific game scenario or a 'What if?' question.  
    **Example:** *"Should we bowl a spinner to a new batsman in the powerplay?"*
    """)
    
    user_query = st.text_input("Ask the Coach:", key="tactics_input")
    if st.button("GET THE TEA ☕"):
        if user_query:
            trigger_meme_effect()
            with st.spinner("Consulting the script... ✍️"):
                response = model.generate_content(user_query)
                st.markdown(f"**Coach's Verdict:** {response.text}")
    st.markdown("</div>", unsafe_allow_html=True)

# --- TAB 2: AURA CHECK ---
with tab2:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    # Feature Header with Icon
    st.markdown("### 📈 THE VIBE METER")
    st.info("""
    **What is this?** A momentum tracker that tells you which team has the 'Main Character' energy.  
    **How to use:** Paste a snippet of live text commentary from any sports site.  
    **Example:** *"The crowd is silent as Dhoni walks back. The bowler is celebrating wildly!"*
    """)
    
    commentary = st.text_area("Paste Commentary here:", key="aura_input")
    if st.button("VIBE CHECK ✨"):
        if commentary:
            st.snow()
            response = model.generate_content(f"Aura check this: {commentary}")
            st.success(response.text)
    st.markdown("</div>", unsafe_allow_html=True)

# --- TAB 3: SLEDGE SIMULATOR ---
with tab3:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    # Feature Header with Icon
    st.markdown("### 💀 THE ROAST STATION")
    st.info("""
    **What is this?** A gamified banter judge. Rate your insults and upgrade them to 'Savage' level.  
    **How to use:** Type a 'sledge' or joke you'd say to an opposing player.  
    **Example:** *"Your batting average is lower than my phone battery."*
    """)
    
    sledge = st.text_input("Drop your roast:", key="sledge_input")
    if st.button("RATE MY ROAST 🔥"):
        if sledge:
            trigger_meme_effect()
            response = model.generate_content(f"Rate this roast and make it more Gen-Z: {sledge}")
            st.warning(response.text)
    st.markdown("</div>", unsafe_allow_html=True)

# --- TAB 4: VISION UMPIRE ---
with tab4:
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    # Feature Header with Icon
    st.markdown("### 📸 THE VISION UMPIRE")
    st.info("""
    **What is this?** Computer Vision for sports. Gemini 'sees' the game and explains the chaos.  
    **How to use:** Upload a screenshot of the match or point your camera at the TV.  
    **Example:** Upload a photo of a scorecard to get a tactical breakdown.
    """)
    
    choice = st.radio("Pick your source:", ["Upload Screenshot", "Live Camera"], horizontal=True)
    img_data = st.file_uploader("Drop image here", type=['png','jpg','jpeg']) if choice == "Upload Screenshot" else st.camera_input("Scan Screen")

    if img_data:
        img = Image.open(img_data)
        st.image(img, width=300)
        if st.button("ANALYZE MOMENT 👁️"):
            with st.spinner("Gemini is watching..."):
                response = model.generate_content(["What is happening in this cricket match? Give a tactical take.", img])
                st.info(response.text)
    st.markdown("</div>", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.caption("🚀 AI DUGOUT 2026 | BUILT WITH GEMINI 2.5 FLASH | GOOGLE CLOUD RUN DEPLOYED")