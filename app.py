import streamlit as st
from data_store import get_bdu_text
from rag import chunk_text
from llm import generate_answer
import base64
from pathlib import Path
from datetime import datetime

# ==================== PAGE CONFIG ====================
st.set_page_config(
    page_title="BDU Assistant | Bharathidasan University",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== UTILITY FUNCTIONS ====================
def get_base64_image(image_path):
    """Convert image to base64 string."""
    try:
        with open(image_path, "rb") as img:
            return base64.b64encode(img.read()).decode()
    except:
        return None

def display_chat_message(role, content):
    """Display a chat message with proper styling."""
    if role == "user":
        st.markdown(f"""
        <div style='
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 1rem 1.5rem;
            border-radius: 18px 18px 4px 18px;
            margin: 0.5rem 0 0.5rem auto;
            max-width: 80%;
            box-shadow: 0 2px 8px rgba(102, 126, 234, 0.2);
        '>
            <strong>You</strong><br>
            {content}
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div style='
            background: white;
            color: #333;
            padding: 1rem 1.5rem;
            border-radius: 18px 18px 18px 4px;
            margin: 0.5rem 0;
            max-width: 80%;
            border: 1px solid rgba(0,0,0,0.06);
            box-shadow: 0 2px 8px rgba(0,0,0,0.04);
        '>
            <strong>BDU Assistant</strong><br>
            {content}
        </div>
        """, unsafe_allow_html=True)

# ==================== STYLES ====================
LOGO_PATH = "assets/bdu_logo.png"
logo_base64 = get_base64_image(LOGO_PATH) if Path(LOGO_PATH).exists() else None

# Apply custom CSS
css = """
<style>
/* Background styling */
.stApp {
    background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
    min-height: 100vh;
}

/* Main container */
.main .block-container {
    max-width: 900px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

/* Header styling */
.main-header {
    text-align: center;
    margin-bottom: 3rem;
    padding-bottom: 2rem;
    border-bottom: 1px solid rgba(0,0,0,0.08);
}

.main-title {
    font-size: 2.5rem;
    font-weight: 300;
    color: #1a237e;
    letter-spacing: -0.5px;
    margin-bottom: 0.5rem;
}

.main-subtitle {
    font-size: 1rem;
    color: #5f6368;
    font-weight: 400;
    letter-spacing: 0.5px;
}

/* Card styling */
.content-card {
    background: white;
    border-radius: 16px;
    padding: 2.5rem;
    margin: 2rem 0;
    box-shadow: 0 4px 20px rgba(0,0,0,0.06);
    border: 1px solid rgba(0,0,0,0.04);
}

/* Form styling */
.stTextInput > div > div > input {
    border-radius: 12px;
    border: 1px solid rgba(0,0,0,0.1);
    padding: 0.75rem 1rem;
    font-size: 1rem;
}

.stTextInput > div > div > input:focus {
    border-color: #667eea;
    box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.1);
}

/* Button styling */
.stButton > button {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 0.75rem 2rem;
    font-weight: 500;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(102, 126, 234, 0.3);
}

/* Sidebar styling */
[data-testid="stSidebar"] {
    background: white;
    border-right: 1px solid rgba(0,0,0,0.06);
}

.sidebar-logo {
    text-align: center;
    margin-bottom: 2rem;
    padding-top: 1rem;
}

.sidebar-title {
    font-size: 1.1rem;
    font-weight: 500;
    color: #1a237e;
    margin-bottom: 1rem;
}

/* Radio buttons */
.stRadio > div {
    gap: 0.5rem;
}

.stRadio label {
    padding: 0.75rem 1rem;
    border-radius: 10px;
    border: 1px solid rgba(0,0,0,0.08);
    background: white;
    transition: all 0.2s ease;
    margin-bottom: 0.5rem;
}

.stRadio label:hover {
    border-color: #667eea;
    background: rgba(102, 126, 234, 0.02);
}

/* Divider */
.custom-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(0,0,0,0.08), transparent);
    margin: 1.5rem 0;
}

/* Info box */
.stAlert {
    border-radius: 12px;
    border: none;
    background: rgba(102, 126, 234, 0.05);
    border-left: 4px solid #667eea;
}

/* Hide Streamlit branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: partial;}

/* Responsive */
@media (max-width: 768px) {
    .main-title {
        font-size: 2rem;
    }
    
    .content-card {
        padding: 1.5rem;
    }
}
/* Target the Form Submit Button specifically */
div[data-testid="stForm"] button {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
    color: white !important;
    border: none !important;
    padding: 0.75rem 2rem !important;
    border-radius: 12px !important;
    transition: all 0.3s ease !important;
}

/* Add a hover effect */
div[data-testid="stForm"] button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4) !important;
    color: white !important;
}
</style>
"""

st.markdown(css, unsafe_allow_html=True)

# ==================== INITIALIZATION ====================
if "history" not in st.session_state:
    st.session_state.history = []

# ==================== SIDEBAR ====================
with st.sidebar:
    # Logo and title
    if logo_base64:
        st.markdown(f"""
        <div class="sidebar-logo">
            <img src='data:image/png;base64,{logo_base64}' width='100'>
            <div style='color: #1a237e; font-weight: 500; margin-top: 0.5rem;'>Bharathidasan University</div>
            <div style='color: #1a237e; font-weight: 500; margin-top: 0.5rem;'>'புதியதோர் உலகம் செய்வோம்'</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('<div class="sidebar-title">Navigation</div>', unsafe_allow_html=True)
    
    # Navigation menu
    menu = st.radio(
        "",
        ["💬 Ask Questions", "📋 Chat History", "ℹ️ About"],
        label_visibility="collapsed"
    )
    
    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
    
    # Clear history
    if st.button("🗑️ Clear History", use_container_width=True):
        st.session_state.history = []
        st.success("History cleared")
        st.rerun()
    
    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
    
    # University info
    st.markdown("""
    <div style='font-size: 0.9rem; color: #666;'>
        <strong>Bharathidasan University</strong><br>
        <a href='https://www.bdu.ac.in' target='_blank' style='color: #667eea;'>bdu.ac.in</a><br><br>
        <em></em>
    </div>
    """, unsafe_allow_html=True)

# ==================== MAIN CONTENT ====================
# Header
st.markdown("""
<div class="main-header">
    <div class="main-title">BDU Academic Assistant</div>
    <div class="main-subtitle">Bharathidasan University • Intelligent Knowledge Platform</div>
</div>
""", unsafe_allow_html=True)

# ==================== ASK QUESTIONS PAGE ====================
if menu == "💬 Ask Questions":
    # Info card
    with st.container():
        st.markdown("""
        <div class="content-card">
            <h3 style='color: #1a237e; font-weight: 300; margin-top: 0;'>Ask Anything About BDU</h3>
            <p style='color: #666; line-height: 1.6;'>
                This assistant can provide information about admissions, programs, academic calendar, 
                examinations, departments, campus facilities, and university policies.
            </p>
            <div style='margin: 1.5rem 0; padding: 1.5rem; background: rgba(102, 126, 234, 0.03); border-radius: 10px;'>
                <div style='font-size: 0.9rem; color: #667eea; font-weight: 500; margin-bottom: 0.5rem;'>Topics Covered:</div>
                <div style='display: grid; grid-template-columns: repeat(2, 1fr); gap: 0.5rem; font-size: 0.9rem;'>
                    <div>• Admissions & Programs</div>
                    <div>• Academic Calendar</div>
                    <div>• Examinations & Results</div>
                    <div>• Departments & Faculty</div>
                    <div>• Campus Facilities</div>
                    <div>• University Policies</div>
                </div>
            </div>
            <div style='font-size: 0.85rem; color: #888; font-style: italic;'>
                Responses are based on official university information.
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Query form
    with st.form(key="query_form", clear_on_submit=False):
        col1, col2 = st.columns([4, 1])
        with col1:
            query = st.text_input(
                "",
                placeholder="Example: What are the admission requirements for MBA?",
                label_visibility="collapsed",
                 key="user_input"

            )
        with col2:
            ask_button = st.form_submit_button("Ask →", use_container_width=True)
        
    # Process query
    if ask_button and query.strip():
        with st.spinner("Processing your query..."):
            # Get data and generate response
            raw_text = get_bdu_text()
            chunks = chunk_text(raw_text)
            response = generate_answer(query, chunks)
            
            # Save to history
            st.session_state.history.append({
                "question": query,
                "answer": response,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M")
            })
            
            # Display conversation in a card
            
            # Display messages
            display_chat_message("user", query)
            display_chat_message("assistant", response)
            
            st.markdown('</div>', unsafe_allow_html=True)
    
    # Show latest conversation if exists
    elif st.session_state.history:
        latest = st.session_state.history[-1]
    
        display_chat_message("user", latest["question"])
        display_chat_message("assistant", latest["answer"])
        
        st.markdown('</div>', unsafe_allow_html=True)

# ==================== CHAT HISTORY PAGE ====================
elif menu == "📋 Chat History":
    with st.container():
        
        if not st.session_state.history:
            st.info("No conversations yet. Start by asking a question on the 'Ask Questions' page.")
        else:
            for idx, chat in enumerate(reversed(st.session_state.history)):
                if idx > 0:
                    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
                
                if "timestamp" in chat:
                    st.markdown(f"<div style='font-size: 0.85rem; color: #888; margin-bottom: 0.5rem;'>{chat['timestamp']}</div>", unsafe_allow_html=True)
                
                display_chat_message("user", chat["question"])
                display_chat_message("assistant", chat["answer"])
        
        st.markdown('</div>', unsafe_allow_html=True)

# ==================== ABOUT PAGE ====================
elif menu == "ℹ️ About":
    with st.container():
       
        st.markdown("""
        <h3 style='color: #1a237e; font-weight: 300; margin-top: 0;'>About BDU Academic Assistant</h3>
        
        <p style='color: #666; line-height: 1.6;'>
            A specialized AI assistant designed to provide accurate, up-to-date information 
            about Bharathidasan University using official sources and advanced language models.
        </p>
        
        <div style='margin: 2rem 0;'>
            <h4 style='color: #1a237e; font-weight: 400; margin-bottom: 1rem;'>Technology Stack</h4>
            <div style='display: grid; grid-template-columns: repeat(2, 1fr); gap: 1rem;'>
                <div style='background: rgba(102, 126, 234, 0.05); padding: 1rem; border-radius: 8px;'>
                    <div style='color: #667eea; font-weight: 500;'>🧠 RAG System</div>
                    <div style='font-size: 0.9rem; color: #666;'>Retrieval-Augmented Generation</div>
                </div>
                <div style='background: rgba(102, 126, 234, 0.05); padding: 1rem; border-radius: 8px;'>
                    <div style='color: #667eea; font-weight: 500;'>🤖 Language Model</div>
                    <div style='font-size: 0.9rem; color: #666;'>Advanced AI Processing</div>
                </div>
                <div style='background: rgba(102, 126, 234, 0.05); padding: 1rem; border-radius: 8px;'>
                    <div style='color: #667eea; font-weight: 500;'>📊 Vector Database</div>
                    <div style='font-size: 0.9rem; color: #666;'>Semantic Search</div>
                </div>
                <div style='background: rgba(102, 126, 234, 0.05); padding: 1rem; border-radius: 8px;'>
                    <div style='color: #667eea; font-weight: 500;'>🎨 Streamlit</div>
                    <div style='font-size: 0.9rem; color: #666;'>Web Interface</div>
                </div>
            </div>
        </div>
        
        <div style='margin: 2rem 0; padding: 1.5rem; background: rgba(102, 126, 234, 0.03); border-radius: 10px;'>
            <h4 style='color: #1a237e; font-weight: 400; margin-bottom: 1rem;'>Data Sources</h4>
            <div style='font-size: 0.9rem; color: #666; line-height: 1.8;'>
                • Official BDU Website and Portals<br>
                • Academic Calendars and Schedules<br>
                • University Publications and Announcements<br>
                • Departmental Information and Brochures<br>
                • Faculty Directories and Course Catalogs
            </div>
        </div>
        
        <div style='margin: 2rem 0; padding: 1.5rem; background: rgba(255, 107, 107, 0.05); border-radius: 10px; border-left: 4px solid #ff6b6b;'>
            <h4 style='color: #ff6b6b; font-weight: 400; margin-bottom: 1rem;'>Important Notice</h4>
            <div style='font-size: 0.9rem; color: #666; line-height: 1.6;'>
                This assistant provides informational responses based on publicly available data. 
                For official decisions, academic requirements, or official documentation, 
                please contact the relevant university departments directly.
            </div>
        </div>
        
        <div style='font-size: 0.85rem; color: #888; font-style: italic; margin-top: 2rem;'>
            Last updated: """ + datetime.now().strftime("%B %d, %Y") + """
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)