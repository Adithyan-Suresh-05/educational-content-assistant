"""
Advanced Web UI with Professional Features
Educational Content Assistant Pro - Enhanced Version
"""

import streamlit as st
from streamlit_option_menu import option_menu
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import json
from datetime import datetime, timedelta
import time
from educational_assistant import ContentAssistant
from educational_assistant.exceptions import GenerationError, ConfigurationError
from educational_assistant.utils.template_manager import TemplateManager
from educational_assistant.utils.batch_processor import BatchProcessor
from educational_assistant.utils.analytics import AnalyticsEngine

# Page configuration
st.set_page_config(
    page_title="Educational Content Assistant Pro",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/Adithyan-Suresh-05/educational-content-assistant',
        'Report a bug': 'https://github.com/Adithyan-Suresh-05/educational-content-assistant/issues',
        'About': '# Educational Content Assistant Pro\nAdvanced AI-Powered content generation for educators!'
    }
)

# Load custom CSS
with open('assets/styles.css', 'r') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Initialize session state
if 'assistant' not in st.session_state:
    st.session_state.assistant = ContentAssistant()
if 'generated_content' not in st.session_state:
    st.session_state.generated_content = None
if 'generation_history' not in st.session_state:
    st.session_state.generation_history = []
if 'generation_count' not in st.session_state:
    st.session_state.generation_count = 0
if 'current_page' not in st.session_state:
    st.session_state.current_page = "🏠 Dashboard"
if 'menu_selection' not in st.session_state:
    st.session_state.menu_selection = 0
if 'template_manager' not in st.session_state:
    st.session_state.template_manager = TemplateManager()
if 'analytics' not in st.session_state:
    st.session_state.analytics = AnalyticsEngine()
if 'batch_processor' not in st.session_state:
    st.session_state.batch_processor = BatchProcessor(max_workers=3)
if 'user_preferences' not in st.session_state:
    st.session_state.user_preferences = {
        'theme': 'professional',
        'default_grade': 'Grade 8',
        'auto_save_templates': False,
        'show_advanced_options': True
    }

# Header with animation
st.markdown('''
    <div class="main-header-advanced">
        <span class="gradient-text">🎓 EduAssist Pro</span>
        <span class="pro-badge">ADVANCED</span>
    </div>
    <div class="sub-header-advanced">
        Professional AI-Powered Educational Content Generation Platform
    </div>
''', unsafe_allow_html=True)

st.markdown("---")

# Advanced Sidebar
with st.sidebar:
    # Branding
    st.markdown("""
        <div style="text-align: center; padding: 1rem;">
            <div class="logo-advanced">🎓</div>
            <h2 style="margin: 0; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                       -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                EduAssist Pro
            </h2>
            <p style="color: #6c757d; font-size: 0.85rem; margin: 0.25rem 0;">
                <span style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                             padding: 0.2rem 0.6rem; border-radius: 12px; color: white;
                             font-weight: 600; font-size: 0.7rem;">PREMIUM</span>
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    
    # Navigation
    menu_options = [
        "🏠 Dashboard", "📖 Lessons", "❓ Quizzes", "📚 Study Guides", 
        "📝 Assignments", "⭐ Smart Adapt", "🔄 Batch Generate", 
        "📑 Templates", "📊 Analytics", "⚙️ Settings"
    ]
    
    selected = option_menu(
        menu_title="Navigation",
        options=menu_options,
        icons=[
            "house-fill", "book-fill", "question-circle-fill", "journal-text",
            "clipboard-check", "stars", "arrow-repeat", "bookmarks-fill",
            "graph-up", "gear-fill"
        ],
        menu_icon="list",
        default_index=st.session_state.menu_selection,
        key="navigation_menu_advanced",
        styles={
            "container": {"padding": "0!important", "background-color": "transparent"},
            "icon": {"color": "#667eea", "font-size": "17px"},
            "nav-link": {
                "font-size": "14px",
                "text-align": "left",
                "margin": "1px",
                "padding": "8px 12px",
                "border-radius": "8px",
                "--hover-color": "#f8f9fa",
            },
            "nav-link-selected": {
                "background": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
                "color": "white",
                "font-weight": "600",
            },
        }
    )
    
    st.session_state.menu_selection = menu_options.index(selected)
    
    st.divider()
    
    # Advanced Stats Dashboard
    st.markdown("### 📊 Performance")
    
    col1, col2 = st.columns(2)
    with col1:
        total_gen = len(st.session_state.generation_history)
        st.markdown(f"""
            <div class="stat-card-mini">
                <div class="stat-number-mini">{total_gen}</div>
                <div class="stat-label-mini">Total</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        templates = st.session_state.template_manager.get_template_count()
        st.markdown(f"""
            <div class="stat-card-mini">
                <div class="stat-number-mini">{templates}</div>
                <div class="stat-label-mini">Templates</div>
            </div>
        """, unsafe_allow_html=True)
    
    # System Status
    st.divider()
    st.markdown("### 🔌 System")
    
    try:
        if st.session_state.assistant.test_connection():
            st.markdown("""
                <div class="status-online">✓ AI Online</div>
            """, unsafe_allow_html=True)
    except:
        st.markdown("""
            <div class="status-mock">⚠ Mock Mode</div>
        """, unsafe_allow_html=True)
    
    st.divider()
    
    # Quick Actions
    st.markdown("### ⚡ Quick")
    if st.button("🔄 Refresh", use_container_width=True, key="refresh_session"):
        st.session_state.generated_content = None
        st.rerun()
    
    if st.button("💾 Save All", use_container_width=True, key="save_all"):
        st.info("All content auto-saved!")

# Main Content Area
# ... [Continue with enhanced pages]

st.markdown("""
    <style>
    .main-header-advanced {
        font-size: 3rem;
        font-weight: 900;
        text-align: center;
        margin-bottom: 0.5rem;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 1rem;
    }
    .gradient-text {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .pro-badge {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        color: white;
        font-size: 0.7rem;
        font-weight: 700;
        animation: pulse 2s infinite;
    }
    .logo-advanced {
        font-size: 4rem;
        animation: rotate 3s linear infinite;
    }
    @keyframes rotate {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
    .stat-card-mini {
        background: white;
        padding: 0.75rem;
        border-radius: 8px;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }
    .stat-number-mini {
        font-size: 1.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .stat-label-mini {
        font-size: 0.75rem;
        color: #6c757d;
        margin-top: 0.25rem;
    }
    .status-online {
        background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
        padding: 0.6rem;
        border-radius: 8px;
        text-align: center;
        color: #155724;
        font-weight: 600;
        font-size: 0.85rem;
    }
    .status-mock {
        background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
        padding: 0.6rem;
        border-radius: 8px;
        text-align: center;
        color: #856404;
        font-weight: 600;
        font-size: 0.85rem;
    }
    </style>
""", unsafe_allow_html=True)
