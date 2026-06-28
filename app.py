import streamlit as st

st.set_page_config(
    page_title="ORBIT",
    layout="wide",
    page_icon="🚀"
)

# ---------------------------------
# CSS
# ---------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;700&display=swap');

html, body, .stApp{
    background:#050816;
    color:white;
    font-family:'Space Grotesk',sans-serif;
}

/* animated mesh */

.stApp{
background:
radial-gradient(circle at 20% 20%, #4f46e5 0%, transparent 30%),
radial-gradient(circle at 80% 30%, #06b6d4 0%, transparent 25%),
radial-gradient(circle at 60% 80%, #9333ea 0%, transparent 25%),
#050816;
}

/* remove streamlit padding */

.block-container{
padding-top:1rem;
padding-bottom:1rem;
max-width:100%;
}

/* cards */

.panel{
background:rgba(255,255,255,0.05);
border:1px solid rgba(255,255,255,0.08);
backdrop-filter:blur(20px);
border-radius:24px;
padding:20px;
height:100%;
box-shadow:
0 0 40px rgba(255,255,255,0.03);
}

/* title */

.main-title{
font-size:60px;
font-weight:800;
line-height:1;
}

.gradient{
background:linear-gradient(
90deg,
#60a5fa,
#22d3ee,
#c084fc
);
-webkit-background-clip:text;
-webkit-text-fill-color:transparent;
}

/* stat cards */

.stat{
text-align:center;
padding:20px;
border-radius:18px;
background:rgba(255,255,255,0.03);
}

.stat h2{
margin:0;
font-size:34px;
}

.stat p{
color:#9ca3af;
}

/* floating dock */

.dock{
position:fixed;
bottom:20px;
left:50%;
transform:translateX(-50%);
width:70%;
background:rgba(20,20,20,.9);
padding:10px;
border-radius:30px;
backdrop-filter:blur(20px);
border:1px solid rgba(255,255,255,.08);
}

/* badges */

.badge{
display:inline-block;
padding:8px 14px;
border-radius:30px;
background:#111827;
border:1px solid rgba(255,255,255,.08);
margin-right:8px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------
# TOP BAR
# ---------------------------------

st.markdown("""
<div style="display:flex;
justify-content:space-between;
align-items:center;
margin-bottom:20px;">

<div>
<h1 class="main-title">
<span class="gradient">ORBIT</span>
</h1>
</div>

<div>
<span class="badge">🟢 Systems Online</span>
<span class="badge">⚡ AI Active</span>
</div>

</div>
""", unsafe_allow_html=True)

# ---------------------------------
# LAYOUT
# ---------------------------------

left, center, right = st.columns([1.2,2.5,1.2])

# ---------------------------------
# LEFT
# ---------------------------------

with left:

    st.markdown("""
    <div class='panel'>
    <h3>Workspace</h3>

    📁 Weather Analysis<br><br>
    📈 Market Research<br><br>
    ⚙️ Linux Automation<br><br>
    🧠 AI Assistant<br><br>
    📊 Reports<br><br>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class='panel'>
    <h3>Recent Activity</h3>

    • Weather queried<br>
    • Stock checked<br>
    • Command executed<br>
    • Report generated<br>

    </div>
    """, unsafe_allow_html=True)

# ---------------------------------
# CENTER
# ---------------------------------

with center:

    st.markdown("""
    <div class='panel'>
    <h2>Mission Control</h2>
    <p>
    Ask anything. Analyze weather, markets,
    execute commands, generate insights.
    </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    c1,c2,c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class='stat'>
        <h2>72°</h2>
        <p>Weather</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class='stat'>
        <h2>+4.2%</h2>
        <p>Market</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class='stat'>
        <h2>99.9%</h2>
        <p>Uptime</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class='panel'>
    <h3>AI Workspace</h3>

    Your responses, charts,
    analysis, reports and command outputs
    appear here.

    </div>
    """, unsafe_allow_html=True)

# ---------------------------------
# RIGHT
# ---------------------------------

with right:

    st.markdown("""
    <div class='panel'>
    <h3>System Health</h3>

    CPU: 28%<br><br>
    RAM: 63%<br><br>
    Network: Stable<br><br>
    APIs: Online

    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class='panel'>
    <h3>Agent Status</h3>

    🟢 Ready<br><br>
    🌤 Weather Tool<br><br>
    📈 Stock Tool<br><br>
    ⚙️ Command Tool

    </div>
    """, unsafe_allow_html=True)

# ---------------------------------
# CHAT
# ---------------------------------

prompt = st.chat_input(
    "Ask ORBIT anything..."
)

if prompt:
    st.write("User:", prompt)