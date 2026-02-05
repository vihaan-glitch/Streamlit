import streamlit as st
import base64

# Set page config
st.set_page_config(
    page_title="Raga × Jazz Fusion Studio",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for Stable Audio-inspired design
def load_css():
    st.markdown("""
    <style>
    /* Import modern fonts */
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=JetBrains+Mono:wght@400;600&display=swap');
    
    /* Global styles */
    * {
        font-family: 'DM Sans', sans-serif;
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Main container background */
    .stApp {
        background: linear-gradient(135deg, #0a0e1a 0%, #1a1625 50%, #0f1419 100%);
        color: #e4e4e7;
    }
    
    /* Custom header */
    .main-header {
        background: rgba(15, 15, 25, 0.6);
        backdrop-filter: blur(20px);
        border-bottom: 1px solid rgba(139, 92, 246, 0.1);
        padding: 1rem 2rem;
        margin: -1rem -1rem 2rem -1rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    
    .logo {
        font-size: 1.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #8b5cf6 0%, #ec4899 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -0.5px;
    }
    
    .nav-pills {
        display: flex;
        gap: 0.5rem;
        background: rgba(30, 30, 45, 0.4);
        padding: 0.4rem;
        border-radius: 12px;
        border: 1px solid rgba(139, 92, 246, 0.15);
    }
    
    .nav-pill {
        padding: 0.6rem 1.2rem;
        border-radius: 8px;
        cursor: pointer;
        transition: all 0.3s ease;
        font-weight: 500;
        font-size: 0.9rem;
        border: none;
        background: transparent;
        color: #a1a1aa;
    }
    
    .nav-pill:hover {
        background: rgba(139, 92, 246, 0.1);
        color: #e4e4e7;
    }
    
    .nav-pill.active {
        background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%);
        color: white;
        box-shadow: 0 4px 12px rgba(139, 92, 246, 0.3);
    }
    
    /* Three-panel layout */
    .panel-container {
        display: grid;
        grid-template-columns: 380px 1fr 320px;
        gap: 1.5rem;
        margin-top: 2rem;
    }
    
    .panel {
        background: rgba(20, 20, 35, 0.5);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(139, 92, 246, 0.1);
        border-radius: 16px;
        padding: 1.5rem;
        height: calc(100vh - 180px);
        overflow-y: auto;
    }
    
    .panel::-webkit-scrollbar {
        width: 8px;
    }
    
    .panel::-webkit-scrollbar-track {
        background: rgba(30, 30, 45, 0.3);
        border-radius: 4px;
    }
    
    .panel::-webkit-scrollbar-thumb {
        background: rgba(139, 92, 246, 0.3);
        border-radius: 4px;
    }
    
    .panel::-webkit-scrollbar-thumb:hover {
        background: rgba(139, 92, 246, 0.5);
    }
    
    /* Input Panel */
    .input-panel {
        grid-column: 1;
    }
    
    .preview-panel {
        grid-column: 2;
    }
    
    .history-panel {
        grid-column: 3;
    }
    
    /* Section headers */
    .section-header {
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
        color: #71717a;
        margin-bottom: 0.75rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    /* Text area styling */
    .stTextArea textarea {
        background: rgba(30, 30, 45, 0.6) !important;
        border: 1px solid rgba(139, 92, 246, 0.2) !important;
        border-radius: 12px !important;
        color: #e4e4e7 !important;
        font-size: 0.95rem !important;
        padding: 1rem !important;
        transition: all 0.3s ease !important;
        font-family: 'DM Sans', sans-serif !important;
    }
    
    .stTextArea textarea:focus {
        border-color: rgba(139, 92, 246, 0.5) !important;
        box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.1) !important;
    }
    
    /* Select box styling */
    .stSelectbox > div > div {
        background: rgba(30, 30, 45, 0.6) !important;
        border: 1px solid rgba(139, 92, 246, 0.2) !important;
        border-radius: 12px !important;
        color: #e4e4e7 !important;
    }
    
    /* Button styling */
    .stButton button {
        background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.75rem 1.5rem !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        width: 100% !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 12px rgba(139, 92, 246, 0.3) !important;
    }
    
    .stButton button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(139, 92, 246, 0.4) !important;
    }
    
    /* Cards */
    .fusion-card {
        background: rgba(30, 30, 45, 0.4);
        border: 1px solid rgba(139, 92, 246, 0.15);
        border-radius: 12px;
        padding: 1.25rem;
        margin-bottom: 1rem;
        transition: all 0.3s ease;
    }
    
    .fusion-card:hover {
        border-color: rgba(139, 92, 246, 0.3);
        background: rgba(30, 30, 45, 0.6);
        transform: translateY(-2px);
    }
    
    .card-title {
        font-size: 0.95rem;
        font-weight: 600;
        color: #e4e4e7;
        margin-bottom: 0.5rem;
    }
    
    .card-subtitle {
        font-size: 0.85rem;
        color: #a1a1aa;
        font-family: 'JetBrains Mono', monospace;
    }
    
    /* Badge */
    .badge {
        display: inline-block;
        padding: 0.35rem 0.75rem;
        background: rgba(139, 92, 246, 0.15);
        border: 1px solid rgba(139, 92, 246, 0.3);
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 600;
        color: #c4b5fd;
        margin-bottom: 0.5rem;
    }
    
    /* Info container */
    .info-container {
        background: rgba(59, 130, 246, 0.1);
        border-left: 3px solid #3b82f6;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    
    /* History items */
    .history-item {
        background: rgba(30, 30, 45, 0.4);
        border: 1px solid rgba(139, 92, 246, 0.1);
        border-radius: 10px;
        padding: 1rem;
        margin-bottom: 0.75rem;
        cursor: pointer;
        transition: all 0.2s ease;
    }
    
    .history-item:hover {
        border-color: rgba(139, 92, 246, 0.3);
        background: rgba(30, 30, 45, 0.6);
    }
    
    .history-time {
        font-size: 0.75rem;
        color: #71717a;
        font-family: 'JetBrains Mono', monospace;
    }
    
    /* Metrics */
    .metric-row {
        display: flex;
        gap: 1rem;
        margin: 1rem 0;
    }
    
    .metric-box {
        flex: 1;
        background: rgba(30, 30, 45, 0.4);
        border: 1px solid rgba(139, 92, 246, 0.15);
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
    }
    
    .metric-value {
        font-size: 1.75rem;
        font-weight: 700;
        background: linear-gradient(135deg, #8b5cf6 0%, #ec4899 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .metric-label {
        font-size: 0.75rem;
        color: #a1a1aa;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-top: 0.25rem;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(30, 30, 45, 0.4) !important;
        border: 1px solid rgba(139, 92, 246, 0.15) !important;
        border-radius: 10px !important;
        color: #e4e4e7 !important;
        font-weight: 500 !important;
    }
    
    .streamlit-expanderContent {
        background: rgba(20, 20, 35, 0.3) !important;
        border: 1px solid rgba(139, 92, 246, 0.1) !important;
        border-top: none !important;
        border-radius: 0 0 10px 10px !important;
    }
    
    /* Slider */
    .stSlider > div > div > div {
        background: rgba(139, 92, 246, 0.3) !important;
    }
    
    /* Audio player simulation */
    .audio-player {
        background: rgba(30, 30, 45, 0.6);
        border: 1px solid rgba(139, 92, 246, 0.2);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    
    .waveform {
        height: 80px;
        background: linear-gradient(90deg, 
            rgba(139, 92, 246, 0.1) 0%, 
            rgba(139, 92, 246, 0.2) 50%, 
            rgba(139, 92, 246, 0.1) 100%);
        border-radius: 8px;
        margin-bottom: 1rem;
        position: relative;
        overflow: hidden;
    }
    
    .waveform::before {
        content: '';
        position: absolute;
        height: 100%;
        width: 2px;
        background: #8b5cf6;
        left: 50%;
        animation: pulse 1.5s ease-in-out infinite;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 0.3; }
        50% { opacity: 1; }
    }
    
    .playback-controls {
        display: flex;
        align-items: center;
        gap: 1rem;
    }
    
    .play-button {
        width: 40px;
        height: 40px;
        border-radius: 50%;
        background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%);
        border: none;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        transition: all 0.3s ease;
    }
    
    .play-button:hover {
        transform: scale(1.1);
        box-shadow: 0 4px 12px rgba(139, 92, 246, 0.4);
    }
    
    /* Responsive */
    @media (max-width: 1200px) {
        .panel-container {
            grid-template-columns: 1fr;
        }
        
        .panel {
            height: auto;
            min-height: 400px;
        }
    }
    
    /* Animation */
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .panel {
        animation: fadeIn 0.5s ease-out;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
if 'current_page' not in st.session_state:
    st.session_state.current_page = "Studio"
if 'generation_history' not in st.session_state:
    st.session_state.generation_history = []
if 'current_prompt' not in st.session_state:
    st.session_state.current_prompt = ""

# Load CSS
load_css()

# Custom header
st.markdown("""
<div class="main-header">
    <div class="logo">⚡ Raga × Jazz Studio</div>
    <div class="nav-pills">
        <button class="nav-pill active" onclick="return false;">Studio</button>
        <button class="nav-pill" onclick="return false;">Library</button>
        <button class="nav-pill" onclick="return false;">Learn</button>
        <button class="nav-pill" onclick="return false;">About</button>
    </div>
</div>
""", unsafe_allow_html=True)

# Navigation using tabs (hidden but functional)
tab1, tab2, tab3, tab4 = st.tabs(["Studio", "Project", "Learn", "About"])

with tab1:
    # Three-panel layout
    col1, col2, col3 = st.columns([1.2, 2, 1])
    
    with col1:
        st.markdown('<div class="panel input-panel">', unsafe_allow_html=True)
        st.markdown('<div class="section-header">🎵 INPUT PANEL</div>', unsafe_allow_html=True)
        
        # Model selection
        st.markdown('<div class="section-header" style="margin-top: 1.5rem;">Model</div>', unsafe_allow_html=True)
        model = st.selectbox(
            "Select Fusion Model",
            ["Raga-Jazz Fusion 2.0", "Classical Raga Base", "Jazz Harmony Explorer", "Experimental Fusion"],
            label_visibility="collapsed"
        )
        
        st.markdown(f'<div class="badge">💎 2 credits per generation</div>', unsafe_allow_html=True)
        
        # Text prompt
        st.markdown('<div class="section-header" style="margin-top: 1.5rem;">Prompt</div>', unsafe_allow_html=True)
        prompt = st.text_area(
            "Describe your fusion composition",
            placeholder="e.g., Yaman raga with modal jazz piano, slow tempo, contemplative mood, Miles Davis inspired...",
            height=120,
            key="main_prompt",
            label_visibility="collapsed"
        )
        
        # Prompt library expander
        with st.expander("📚 Prompt Library"):
            st.markdown("""
            **Classical Fusion:**
            - "Bhairav raga meets bebop, fast tempo, virtuosic"
            - "Kafi raga with Bill Evans style chords, introspective"
            
            **Experimental:**
            - "Marwa raga fusion with John Coltrane modal approach"
            - "Bhairavi ascending scale over jazz walking bass"
            """)
        
        # Advanced settings
        with st.expander("⚙️ Advanced Settings"):
            steps = st.slider("Generation Steps", 10, 100, 50)
            temperature = st.slider("Creativity Temperature", 0.0, 1.0, 0.7)
            seed = st.number_input("Seed (optional)", min_value=0, value=0, help="0 for random")
        
        # Generate button
        st.markdown('<div style="margin-top: 1.5rem;"></div>', unsafe_allow_html=True)
        if st.button("🎼 Generate Fusion", use_container_width=True):
            if prompt:
                st.session_state.current_prompt = prompt
                st.session_state.generation_history.insert(0, {
                    "prompt": prompt,
                    "model": model,
                    "time": "Just now"
                })
                st.success("✨ Generation complete!")
            else:
                st.warning("Please enter a prompt")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="panel preview-panel">', unsafe_allow_html=True)
        st.markdown('<div class="section-header">🎧 PREVIEW</div>', unsafe_allow_html=True)
        
        if st.session_state.current_prompt:
            # Audio player simulation
            st.markdown("""
            <div class="audio-player">
                <div class="waveform"></div>
                <div class="playback-controls">
                    <div class="play-button">▶</div>
                    <div style="flex: 1; color: #a1a1aa; font-size: 0.85rem;">00:00 / 02:45</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Current generation info
            st.markdown('<div class="fusion-card">', unsafe_allow_html=True)
            st.markdown(f'<div class="card-title">Current Generation</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="card-subtitle">Prompt: {st.session_state.current_prompt}</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Action buttons
            col_a, col_b, col_c, col_d = st.columns(4)
            with col_a:
                st.button("📋 Copy Prompt", use_container_width=True)
            with col_b:
                st.button("🔄 Regenerate", use_container_width=True)
            with col_c:
                st.button("⬇️ Download", use_container_width=True)
            with col_d:
                st.button("🔗 Share", use_container_width=True)
            
            # Feedback
            col_e, col_f = st.columns(2)
            with col_e:
                st.button("👍 Good", use_container_width=True)
            with col_f:
                st.button("👎 Needs Work", use_container_width=True)
            
            # Musical analysis
            st.markdown('<div class="section-header" style="margin-top: 2rem;">🎼 Musical Analysis</div>', unsafe_allow_html=True)
            
            st.markdown("""
            <div class="fusion-card">
                <div class="card-title">Detected Elements</div>
                <div style="margin-top: 0.75rem;">
                    <div class="badge">Raga: Yaman</div>
                    <div class="badge">Scale: Lydian</div>
                    <div class="badge">Tempo: 72 BPM</div>
                    <div class="badge">Key: C Major</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            with st.expander("🎹 Harmonic Analysis"):
                st.markdown("""
                **Chord Progression:**
                - Cmaj7 - Dmaj7 - Em7 - Fmaj7
                
                **Raga Compatibility:**
                - Strong compatibility with Yaman thaat
                - Modal interchange with Lydian mode
                - Recommended ornamentations: Meend, Gamak
                """)
        else:
            st.markdown("""
            <div class="info-container">
                <div style="font-size: 2rem; text-align: center; margin-bottom: 1rem;">🎵</div>
                <div style="text-align: center; color: #a1a1aa;">
                    Enter a prompt and click Generate to create your fusion composition
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="panel history-panel">', unsafe_allow_html=True)
        st.markdown('<div class="section-header">📚 HISTORY</div>', unsafe_allow_html=True)
        
        # Stats
        st.markdown("""
        <div class="metric-row">
            <div class="metric-box">
                <div class="metric-value">24</div>
                <div class="metric-label">Generated</div>
            </div>
            <div class="metric-box">
                <div class="metric-value">8</div>
                <div class="metric-label">Saved</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Filter
        filter_option = st.selectbox(
            "Filter by",
            ["All Time", "Today", "This Week", "This Month"],
            label_visibility="collapsed"
        )
        
        st.markdown('<div class="section-header" style="margin-top: 1.5rem;">Recent Generations</div>', unsafe_allow_html=True)
        
        # History items
        if st.session_state.generation_history:
            for idx, item in enumerate(st.session_state.generation_history[:5]):
                st.markdown(f"""
                <div class="history-item">
                    <div class="card-title">{item['prompt'][:40]}...</div>
                    <div class="history-time">{item['time']} • {item['model']}</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="text-align: center; color: #71717a; padding: 2rem 1rem; font-size: 0.9rem;">
                No generation history yet.<br>Start creating!
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)

with tab2:
    st.markdown('<div class="panel" style="max-width: 900px; margin: 0 auto;">', unsafe_allow_html=True)
    
    st.markdown('<div class="section-header">🎼 PROJECT OVERVIEW</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="fusion-card">
        <div class="card-title">Why Raga and Jazz?</div>
        <div style="margin-top: 0.75rem; color: #a1a1aa; line-height: 1.6;">
            Indian classical music and jazz share a strong emphasis on <strong style="color: #c4b5fd;">improvisation,
            modal exploration, and emotional expression</strong>. While ragas provide strict
            melodic rules and time-based moods, jazz contributes harmonic complexity
            and rhythmic flexibility.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="fusion-card">
        <div class="card-title">Fusion Approach</div>
        <div style="margin-top: 0.75rem; color: #a1a1aa; line-height: 1.6;">
            This project investigates:<br><br>
            • Mapping raga scales to jazz modes<br>
            • Preserving raga identity while introducing jazz chord voicings<br>
            • Generating fusion-compatible tones and motifs<br>
            • Supporting experimentation without violating musical theory
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

with tab3:
    st.markdown('<div class="panel" style="max-width: 900px; margin: 0 auto;">', unsafe_allow_html=True)
    
    st.markdown('<div class="section-header">📖 LEARNING RESOURCES</div>', unsafe_allow_html=True)
    
    col_learn1, col_learn2 = st.columns(2)
    
    with col_learn1:
        st.markdown("""
        <div class="fusion-card">
            <div class="card-title">🎵 Raga Fundamentals</div>
            <div style="margin-top: 0.75rem; color: #a1a1aa; line-height: 1.6; font-size: 0.9rem;">
                Learn about the structure and theory of Indian classical ragas, 
                including thaat systems, characteristic phrases, and improvisation rules.
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="fusion-card">
            <div class="card-title">🎹 Jazz Harmony</div>
            <div style="margin-top: 0.75rem; color: #a1a1aa; line-height: 1.6; font-size: 0.9rem;">
                Explore jazz chord progressions, modal interchange, and 
                improvisational techniques from bebop to modern jazz.
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col_learn2:
        st.markdown("""
        <div class="fusion-card">
            <div class="card-title">🔀 Fusion Techniques</div>
            <div style="margin-top: 0.75rem; color: #a1a1aa; line-height: 1.6; font-size: 0.9rem;">
                Discover how to blend raga melodies with jazz harmonies while 
                maintaining the integrity of both traditions.
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="fusion-card">
            <div class="card-title">🎧 Listen & Learn</div>
            <div style="margin-top: 0.75rem; color: #a1a1aa; line-height: 1.6; font-size: 0.9rem;">
                Access curated examples of successful raga-jazz fusion performances 
                and compositions from pioneering artists.
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

with tab4:
    st.markdown('<div class="panel" style="max-width: 900px; margin: 0 auto;">', unsafe_allow_html=True)
    
    st.markdown('<div class="section-header">ℹ️ ABOUT THIS PROJECT</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="fusion-card">
        <div class="card-title">Mission</div>
        <div style="margin-top: 0.75rem; color: #a1a1aa; line-height: 1.7;">
            This project is a music-technology initiative focused on the fusion of
            <strong style="color: #c4b5fd;">Indian classical ragas and jazz music</strong> through computational and AI-driven methods.
            <br><br>
            The motivation behind this work is to explore how structured musical traditions
            can coexist with improvisational systems in a meaningful and theoretically
            sound way. By combining elements from both genres, the project aims to create
            a tool that supports musicians, composers, and learners in discovering new
            creative possibilities.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="fusion-card">
        <div class="card-title">Vision</div>
        <div style="margin-top: 0.75rem; color: #a1a1aa; line-height: 1.7;">
            The long-term vision includes intelligent tone generation, theoretical explanations,
            and interactive experimentation through an AI-powered studio interface.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="fusion-card">
        <div class="card-title">Contact</div>
        <div style="margin-top: 0.75rem; color: #a1a1aa; line-height: 1.7;">
            For questions, collaboration opportunities, or feedback:
        </div>
        <div style="margin-top: 1rem; padding: 1rem; background: rgba(139, 92, 246, 0.1); border-radius: 8px; 
             font-family: 'JetBrains Mono', monospace; color: #c4b5fd; font-size: 0.9rem;">
            vihaankulkarni28@gmail.com
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)