
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Happy Birthday A 💗",
    page_icon="🎂",
    layout="centered"
)

# Birthday website styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #ffe0ec, #e9ddff, #fff0d9);
}
.main .block-container {
    max-width: 750px;
    padding-top: 35px;
}
h1, h2, p {
    text-align: center;
    color: #9b4776;
}
.subtitle {
    text-align: center;
    color: #9b4776;
    font-size: 18px;
}
.letter {
    background: rgba(255,255,255,0.85);
    padding: 35px;
    border-radius: 25px;
    border: 2px solid #ffc1dc;
    box-shadow: 0 8px 25px rgba(180,90,140,0.15);
    color: #75415e;
    line-height: 1.9;
    font-size: 17px;
}
.signature {
    text-align: right;
    color: #d45b96;
    font-size: 21px;
    font-style: italic;
}
.stButton button {
    background: #ed83b4;
    color: white;
    border: none;
    border-radius: 25px;
    padding: 12px 25px;
    font-size: 17px;
    width: 100%;
}
.stButton button:hover {
    background: #d95c99;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Session state
if "opened" not in st.session_state:
    st.session_state.opened = False

# Floating hearts animation
components.html("""
<style>
body { margin: 0; overflow: hidden; }
.heart {
    position: fixed;
    bottom: -30px;
    font-size: 22px;
    animation: floatUp 7s linear infinite;
    opacity: 0.8;
}
@keyframes floatUp {
    0% { transform: translateY(0) rotate(0deg); opacity: 0; }
    20% { opacity: 1; }
    100% { transform: translateY(-100vh) rotate(360deg); opacity: 0; }
}
</style>
<div id="hearts"></div>
<script>
const container = document.getElementById("hearts");
const emojis = ["💗", "💕", "💖", "🌸", "✨"];
for (let i = 0; i < 18; i++) {
    let heart = document.createElement("div");
    heart.className = "heart";
    heart.innerText = emojis[i % emojis.length];
    heart.style.left = Math.random() * 100 + "%";
    heart.style.animationDelay = Math.random() * 7 + "s";
    container.appendChild(heart);
}
</script>
""", height=0)

# Opening screen
if not st.session_state.opened:

    st.markdown("<h1>💗 A Little Surprise For You 💗</h1>",
                unsafe_allow_html=True)

    st.markdown(
        "<p class='subtitle'>Someone special deserves something special...</p>",
        unsafe_allow_html=True
    )

    components.html("""
    <div style="text-align:center; padding:25px;">
      <div style="
        font-size:110px;
        animation:bounce 1.5s infinite;
        display:inline-block;">
        💌
      </div>
      <style>
      @keyframes bounce {
        0%,100% {transform:translateY(0);}
        50% {transform:translateY(-18px);}
      }
      </style>
      <p style="font-size:18px;color:#a34c7c;">
        A letter filled with love is waiting for you...
      </p>
    </div>
    """, height=190)

    if st.button("💌 Open Your Birthday Letter"):
        st.session_state.opened = True
        st.rerun()

# Birthday letter
else:

    st.balloons()

    st.markdown("<h1>🎂 Happy Birthday, Meri Guriya 🎂</h1>",
                unsafe_allow_html=True)

    st.markdown("""
    <div class="letter">
    <h2>To Someone Special 💗</h2>

    <p>
    Today is all about you, and I hope this little surprise
    brings a beautiful smile to your face.
    </p>

    <p>
    Words may never be enough to explain how special
    someone can be. But today, I just want to remind you
    that you deserve happiness, endless smiles, beautiful
    memories and all the good things life has to offer.
    </p>

    <p>
    May this new chapter of your life bring you peace,
    success, laughter and countless reasons to smile.
    Never stop being the wonderful person you are.
    </p>

    <p>
    No matter how ordinary a day may seem, I hope
    today feels a little more magical.
    </p>

    <p><b>Happy Birthday once again! 💕</b></p>

    <div class="signature">
    te amor mi amor 💗
    </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<h2>🌸 Sending you endless wishes! 🌸</h2>",
                unsafe_allow_html=True)

    if st.button("🎉 Celebrate Again"):
        st.balloons()

    if st.button("💌 Close Letter"):
        st.session_state.opened = False
        st.rerun()
