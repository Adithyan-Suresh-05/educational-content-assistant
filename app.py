"""
Educational Content Assistant - Advanced Web UI
A professional, interactive interface for AI-powered educational content generation
"""

import streamlit as st
from streamlit_option_menu import option_menu
import json
from datetime import datetime
import time
from educational_assistant import ContentAssistant
from educational_assistant.exceptions import GenerationError, ConfigurationError

# Page configuration
st.set_page_config(
    page_title="Educational Content Assistant Pro",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/Adithyan-Suresh-05/educational-content-assistant',
        'Report a bug': 'https://github.com/Adithyan-Suresh-05/educational-content-assistant/issues',
        'About': '# Educational Content Assistant\nAI-Powered content generation for educators!'
    }
)

# Advanced Custom CSS for professional styling
st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main Container */
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    /* Animated Header */
    .main-header {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
        animation: fadeInDown 1s ease-in;
        letter-spacing: -1px;
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .sub-header {
        font-size: 1.3rem;
        color: #6c757d;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: 300;
        animation: fadeIn 1.5s ease-in;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    /* Enhanced Cards */
    .feature-card {
        padding: 2rem;
        border-radius: 16px;
        background: white;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        margin: 1rem 0;
        transition: all 0.3s ease;
        border: 1px solid rgba(0,0,0,0.05);
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(0,0,0,0.15);
    }
    
    /* Gradient Cards */
    .gradient-card {
        padding: 2rem;
        border-radius: 16px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin: 1rem 0;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
        transition: all 0.3s ease;
    }
    
    .gradient-card:hover {
        transform: scale(1.02);
        box-shadow: 0 15px 40px rgba(102, 126, 234, 0.4);
    }
    
    /* Creative Badge with Animation */
    .creative-badge {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 0.4rem 1rem;
        border-radius: 25px;
        font-size: 0.85rem;
        font-weight: 700;
        display: inline-block;
        margin-left: 0.5rem;
        animation: pulse 2s infinite;
        box-shadow: 0 4px 15px rgba(245, 87, 108, 0.3);
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }
    
    /* Success Animation */
    .success-box {
        padding: 1.5rem;
        border-radius: 12px;
        background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
        border-left: 5px solid #28a745;
        color: #155724;
        margin: 1rem 0;
        animation: slideInRight 0.5s ease-out;
        box-shadow: 0 5px 15px rgba(40, 167, 69, 0.2);
    }
    
    @keyframes slideInRight {
        from {
            opacity: 0;
            transform: translateX(50px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    /* Interactive Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 600;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    /* Download Buttons */
    .stDownloadButton > button {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        color: white;
        font-weight: 600;
        border-radius: 10px;
        border: none;
        transition: all 0.3s ease;
    }
    
    .stDownloadButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 20px rgba(17, 153, 142, 0.4);
    }
    
    /* Form Styling */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > select {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* Metrics */
    .stMetric {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
        border-radius: 10px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .streamlit-expanderHeader:hover {
        background: linear-gradient(135deg, #e9ecef 0%, #dee2e6 100%);
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px 10px 0 0;
        padding: 10px 20px;
        background-color: #f8f9fa;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    
    /* Progress Bar */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Sidebar Enhancement */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #ffffff 0%, #f8f9fa 100%);
    }
    
    /* Info Boxes */
    .stAlert {
        border-radius: 12px;
        border-left: 5px solid;
        animation: slideInLeft 0.5s ease-out;
    }
    
    @keyframes slideInLeft {
        from {
            opacity: 0;
            transform: translateX(-50px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    /* Loading Animation */
    .stSpinner > div {
        border-color: #667eea !important;
        border-right-color: transparent !important;
    }
    
    /* Tooltip */
    .tooltip {
        position: relative;
        display: inline-block;
    }
    
    .tooltip .tooltiptext {
        visibility: hidden;
        width: 200px;
        background-color: #555;
        color: #fff;
        text-align: center;
        border-radius: 6px;
        padding: 5px;
        position: absolute;
        z-index: 1;
        bottom: 125%;
        left: 50%;
        margin-left: -100px;
        opacity: 0;
        transition: opacity 0.3s;
    }
    
    .tooltip:hover .tooltiptext {
        visibility: visible;
        opacity: 1;
    }
    
    /* Stats Counter Animation */
    .stat-number {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: countUp 1s ease-out;
    }
    
    @keyframes countUp {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .main-header { font-size: 2rem; }
        .sub-header { font-size: 1rem; }
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'assistant' not in st.session_state:
    st.session_state.assistant = ContentAssistant()
if 'generated_content' not in st.session_state:
    st.session_state.generated_content = None
if 'generation_history' not in st.session_state:
    st.session_state.generation_history = []
if 'show_confetti' not in st.session_state:
    st.session_state.show_confetti = False
if 'generation_count' not in st.session_state:
    st.session_state.generation_count = 0
if 'current_page' not in st.session_state:
    st.session_state.current_page = "🏠 Dashboard"

# Header with animation
st.markdown('<div class="main-header">🎓 Educational Content Assistant Pro</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Transform Teaching with AI-Powered Content Generation</div>', unsafe_allow_html=True)

# Add a subtle divider
st.markdown("---")

# Sidebar navigation
with st.sidebar:
    # Logo and branding
    st.markdown("""
        <div style="text-align: center; padding: 1rem;">
            <div style="font-size: 4rem;">🎓</div>
            <h2 style="margin: 0; color: #667eea;">EduAssist Pro</h2>
            <p style="color: #6c757d; font-size: 0.9rem;">Powered by AI</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    
    # Navigation menu - store selection in session state
    if 'menu_selection' not in st.session_state:
        st.session_state.menu_selection = 0
    
    menu_options = ["🏠 Dashboard", "📖 Lessons", "❓ Quizzes", "📚 Study Guides", "📝 Assignments", "⭐ Smart Adapt", "📊 Analytics", "⚙️ Settings"]
    
    selected = option_menu(
        menu_title="Navigation",
        options=menu_options,
        icons=["house-fill", "book-fill", "question-circle-fill", "journal-text", "clipboard-check", "stars", "graph-up", "gear-fill"],
        menu_icon="list",
        default_index=st.session_state.menu_selection,
        key="navigation_menu",
        styles={
            "container": {"padding": "0!important", "background-color": "transparent"},
            "icon": {"color": "#667eea", "font-size": "18px"},
            "nav-link": {
                "font-size": "15px",
                "text-align": "left",
                "margin": "2px",
                "padding": "10px",
                "border-radius": "10px",
                "--hover-color": "#f8f9fa",
            },
            "nav-link-selected": {
                "background": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
                "color": "white",
                "font-weight": "600",
            },
        }
    )
    
    # Store the current selection index
    st.session_state.menu_selection = menu_options.index(selected)
    
    st.divider()
    
    # Enhanced Quick Stats with animations
    st.markdown("### 📊 Your Stats")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
            <div style="background: white; padding: 1rem; border-radius: 10px; text-align: center; box-shadow: 0 2px 10px rgba(0,0,0,0.05);">
                <div class="stat-number">{len(st.session_state.generation_history)}</div>
                <div style="color: #6c757d; font-size: 0.85rem;">Generated</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div style="background: white; padding: 1rem; border-radius: 10px; text-align: center; box-shadow: 0 2px 10px rgba(0,0,0,0.05);">
                <div class="stat-number">{st.session_state.generation_count}</div>
                <div style="color: #6c757d; font-size: 0.85rem;">This Session</div>
            </div>
        """, unsafe_allow_html=True)
    
    st.divider()
    
    # Interactive Connection Status
    st.markdown("### 🔌 System Status")
    try:
        if st.session_state.assistant.test_connection():
            st.markdown("""
                <div style="background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%); 
                            padding: 0.75rem; border-radius: 10px; text-align: center;
                            border-left: 4px solid #28a745;">
                    <span style="color: #155724; font-weight: 600;">✓ System Online</span>
                </div>
            """, unsafe_allow_html=True)
    except:
        st.markdown("""
            <div style="background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%); 
                        padding: 0.75rem; border-radius: 10px; text-align: center;
                        border-left: 4px solid #ffc107;">
                <span style="color: #856404; font-weight: 600;">⚠ Mock Mode</span>
            </div>
        """, unsafe_allow_html=True)
    
    st.divider()
    
    # Quick Actions
    st.markdown("### ⚡ Quick Actions")
    if st.button("🔄 New Session", use_container_width=True):
        st.session_state.generated_content = None
        st.session_state.generation_count = 0
        st.success("✓ Session refreshed!")
        st.rerun()
    
    if st.button("🗑️ Clear Cache", use_container_width=True):
        try:
            st.session_state.assistant.clear_cache()
            st.success("✓ Cache cleared!")
        except:
            st.error("Failed to clear cache")

# Main content area
if selected == "🏠 Dashboard":
    # Welcome Section with gradient card
    st.markdown("""
        <div class="gradient-card">
            <h1 style="margin: 0; font-size: 2.5rem;">👋 Welcome Back, Educator!</h1>
            <p style="font-size: 1.1rem; margin-top: 0.5rem; opacity: 0.95;">
                Ready to create amazing educational content? Let's get started!
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Interactive Feature Cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div class="feature-card">
                <div style="font-size: 3rem; text-align: center;">📖</div>
                <h3 style="text-align: center; color: #667eea; margin: 1rem 0;">Lesson Plans</h3>
                <p style="text-align: center; color: #6c757d;">
                    Create comprehensive, standards-aligned lesson plans in minutes
                </p>
            </div>
        """, unsafe_allow_html=True)
        if st.button("Create Lesson", key="dash_lesson", use_container_width=True):
            st.session_state.menu_selection = 1  # Index of "📖 Lessons"
            st.rerun()
    
    with col2:
        st.markdown("""
            <div class="feature-card">
                <div style="font-size: 3rem; text-align: center;">❓</div>
                <h3 style="text-align: center; color: #667eea; margin: 1rem 0;">Quizzes</h3>
                <p style="text-align: center; color: #6c757d;">
                    Generate engaging quizzes with multiple question types
                </p>
            </div>
        """, unsafe_allow_html=True)
        if st.button("Create Quiz", key="dash_quiz", use_container_width=True):
            st.session_state.menu_selection = 2  # Index of "❓ Quizzes"
            st.rerun()
    
    with col3:
        st.markdown("""
            <div class="feature-card">
                <div style="font-size: 3rem; text-align: center;">⭐</div>
                <h3 style="text-align: center; color: #667eea; margin: 1rem 0;">Smart Adapt</h3>
                <p style="text-align: center; color: #6c757d;">
                    Differentiate lessons automatically for all learners
                </p>
            </div>
        """, unsafe_allow_html=True)
        if st.button("Try It Now", key="dash_adapt", use_container_width=True):
            st.session_state.menu_selection = 5  # Index of "⭐ Smart Adapt"
            st.rerun()
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Creative Feature Highlight
    st.markdown("""
        <div class="gradient-card">
            <h2 style="margin: 0;">
                <span style="font-size: 2rem;">⭐</span> 
                Featured: Smart Lesson Adaptation Engine
                <span class="creative-badge">AI-POWERED</span>
            </h2>
            <p style="font-size: 1.1rem; margin-top: 1rem; opacity: 0.95;">
                Our revolutionary AI automatically creates three differentiated versions of any lesson:
            </p>
            <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; margin-top: 1.5rem;">
                <div style="background: rgba(255,255,255,0.2); padding: 1rem; border-radius: 10px;">
                    <div style="font-size: 1.5rem;">📘</div>
                    <h4>Below Level</h4>
                    <p style="font-size: 0.9rem;">Extra scaffolding, visual aids, and simplified vocabulary</p>
                </div>
                <div style="background: rgba(255,255,255,0.2); padding: 1rem; border-radius: 10px;">
                    <div style="font-size: 1.5rem;">📗</div>
                    <h4>At Level</h4>
                    <p style="font-size: 0.9rem;">Original content perfectly aligned with grade standards</p>
                </div>
                <div style="background: rgba(255,255,255,0.2); padding: 1rem; border-radius: 10px;">
                    <div style="font-size: 1.5rem;">📕</div>
                    <h4>Above Level</h4>
                    <p style="font-size: 0.9rem;">Advanced challenges and enrichment activities</p>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Recent Activity Section
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 📈 Recent Activity")
        if st.session_state.generation_history:
            for item in list(reversed(st.session_state.generation_history))[:5]:
                with st.expander(f"📄 {item['type']}: {item['title']}", expanded=False):
                    st.markdown(f"**Generated:** {item['timestamp']}")
                    st.markdown(f"**Type:** {item['type']}")
        else:
            st.info("🎯 No content generated yet. Start creating something amazing!")
    
    with col2:
        st.markdown("### 🎯 Quick Tips")
        st.markdown("""
            <div class="feature-card">
                <h4>💡 Pro Tips</h4>
                <ul style="font-size: 0.9rem; line-height: 1.8;">
                    <li>Be specific with topics</li>
                    <li>Use grade-level standards</li>
                    <li>Try Smart Adaptation!</li>
                    <li>Download in multiple formats</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)

elif selected == "📖 Lessons":
    st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 2rem; border-radius: 15px; color: white; margin-bottom: 2rem;">
            <h1 style="margin: 0; font-size: 2.5rem;">📖 Lesson Plan Generator</h1>
            <p style="font-size: 1.1rem; margin-top: 0.5rem; opacity: 0.95;">
                Create comprehensive, engaging lesson plans in seconds
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    with st.form("lesson_form", clear_on_submit=False):
        st.markdown("### ✏️ Lesson Details")
        
        col1, col2 = st.columns(2)
        
        with col1:
            subject = st.text_input("📚 Subject *", placeholder="e.g., Mathematics, Science, History", help="The subject area for your lesson")
            topic = st.text_input("📝 Topic *", placeholder="e.g., Introduction to Fractions", help="Specific topic to cover")
            grade_level = st.text_input("🎓 Grade Level *", placeholder="e.g., Grade 4, High School", help="Target grade level")
        
        with col2:
            duration = st.selectbox("⏱️ Duration", 
                                   ["30 minutes", "45 minutes", "60 minutes", "90 minutes", "Custom"],
                                   index=1)
            if duration == "Custom":
                duration = st.text_input("Custom Duration", placeholder="e.g., 2 hours")
            
            standards = st.text_area("📋 Learning Standards (optional)", 
                                   placeholder="e.g., CCSS.MATH.4.NF.A.1",
                                   help="Curriculum standards this lesson addresses")
        
        with st.expander("⚙️ Advanced Options", expanded=False):
            col3, col4 = st.columns(2)
            with col3:
                include_warmup = st.checkbox("Include Warm-up Activity", value=True)
                include_assessment = st.checkbox("Include Assessment", value=True)
            with col4:
                include_differentiation = st.checkbox("Include Differentiation", value=True)
                include_homework = st.checkbox("Include Homework", value=True)
            
            notes = st.text_area("📌 Additional Notes", 
                               placeholder="Any special requirements, focus areas, or context")
        
        col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])
        with col_btn2:
            submitted = st.form_submit_button("✨ Generate Lesson Plan", use_container_width=True, type="primary")
        
        if submitted:
            if not subject or not topic or not grade_level:
                st.error("⚠️ Please fill in all required fields (marked with *)")
            else:
                # Progress animation
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                status_text.text("🔍 Analyzing requirements...")
                progress_bar.progress(25)
                time.sleep(0.3)
                
                status_text.text("🧠 Generating content with AI...")
                progress_bar.progress(50)
                
                try:
                    lesson = st.session_state.assistant.generate_lesson_plan(
                        subject=subject,
                        topic=topic,
                        grade_level=grade_level,
                        duration=duration
                    )
                    
                    progress_bar.progress(75)
                    status_text.text("✅ Finalizing lesson plan...")
                    time.sleep(0.2)
                    
                    st.session_state.generated_content = lesson
                    st.session_state.generation_history.append({
                        "type": "Lesson Plan",
                        "title": f"{subject}: {topic}",
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "content": lesson
                    })
                    st.session_state.generation_count += 1
                    
                    progress_bar.progress(100)
                    status_text.text("🎉 Success!")
                    time.sleep(0.3)
                    
                    # Clear progress indicators
                    progress_bar.empty()
                    status_text.empty()
                    
                    # Show success with confetti
                    st.balloons()
                    st.success("✅ Lesson plan generated successfully!")
                    st.rerun()
                except Exception as e:
                    progress_bar.empty()
                    status_text.empty()
                    st.error(f"❌ Error: {str(e)}")
    
    # Display generated content with enhanced UI
    if st.session_state.generated_content and hasattr(st.session_state.generated_content, 'to_markdown'):
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("---")
        
        # Success banner
        st.markdown("""
            <div class="success-box">
                <h3 style="margin: 0;">🎉 Your Lesson Plan is Ready!</h3>
                <p style="margin: 0.5rem 0 0 0;">Preview below or download in your preferred format</p>
            </div>
        """, unsafe_allow_html=True)
        
        # Interactive preview with tabs
        tab1, tab2, tab3 = st.tabs(["👁️ Preview", "📊 Details", "💾 Download"])
        
        with tab1:
            st.markdown(st.session_state.generated_content.to_markdown())
        
        with tab2:
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Subject", subject if 'subject' in locals() else "N/A")
            with col2:
                st.metric("Grade Level", grade_level if 'grade_level' in locals() else "N/A")
            with col3:
                st.metric("Duration", duration if 'duration' in locals() else "N/A")
            
            st.markdown("### 📝 Lesson Components")
            components = ["Objectives", "Materials", "Procedures", "Assessment", "Differentiation"]
            for comp in components:
                st.markdown(f"✅ {comp}")
        
        with tab3:
            st.markdown("### 📥 Download Options")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.download_button(
                    "📄 Markdown",
                    st.session_state.generated_content.to_markdown(),
                    file_name=f"lesson_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
                    mime="text/markdown",
                    use_container_width=True
                )
            
            with col2:
                st.download_button(
                    "📋 JSON",
                    st.session_state.generated_content.to_json(),
                    file_name=f"lesson_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                    mime="application/json",
                    use_container_width=True
                )
            
            with col3:
                if st.button("🔄 Generate Another", use_container_width=True):
                    st.session_state.generated_content = None
                    st.rerun()

elif selected == "❓ Quizzes":
    st.markdown("## ❓ Generate Quiz")
    
    with st.form("quiz_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            topic = st.text_input("Topic *", placeholder="e.g., American Revolution, Photosynthesis")
            num_questions = st.slider("Number of Questions", 5, 50, 10)
            difficulty = st.select_slider("Difficulty Level", options=["beginner", "intermediate", "advanced"], value="intermediate")
        
        with col2:
            question_types = st.multiselect(
                "Question Types *",
                ["multiple_choice", "true_false", "short_answer", "essay"],
                default=["multiple_choice", "true_false"]
            )
            grade_level = st.text_input("Grade Level", placeholder="e.g., Grade 8")
            include_answer_key = st.checkbox("Include Answer Key", value=True)
        
        submitted = st.form_submit_button("🎯 Generate Quiz", use_container_width=True)
        
        if submitted:
            if not topic or not question_types:
                st.error("⚠️ Please fill in all required fields (marked with *)")
            else:
                with st.spinner("✨ Generating your quiz..."):
                    try:
                        quiz = st.session_state.assistant.create_quiz(
                            topic=topic,
                            question_types=question_types,
                            num_questions=num_questions,
                            difficulty=difficulty
                        )
                        
                        st.session_state.generated_content = quiz
                        st.session_state.generation_history.append({
                            "type": "Quiz",
                            "title": f"Quiz: {topic}",
                            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "content": quiz
                        })
                        
                        st.success("✅ Quiz generated successfully!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
    
    # Display generated content
    if st.session_state.generated_content:
        st.markdown("---")
        st.markdown("### 📄 Generated Quiz")
        
        # Preview
        with st.expander("👁️ Preview Quiz", expanded=True):
            st.markdown(st.session_state.generated_content.to_markdown())
        
        if include_answer_key:
            with st.expander("🔑 Answer Key"):
                st.markdown(st.session_state.generated_content.get_answer_key())
        
        # Download options
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                "📥 Download Quiz",
                st.session_state.generated_content.to_markdown(),
                file_name=f"quiz_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
                mime="text/markdown"
            )
        with col2:
            if include_answer_key:
                st.download_button(
                    "📥 Download Answer Key",
                    st.session_state.generated_content.get_answer_key(),
                    file_name=f"answer_key_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
                    mime="text/markdown"
                )

elif selected == "📚 Study Guides":
    st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 2rem; border-radius: 15px; color: white; margin-bottom: 2rem;">
            <h1 style="margin: 0; font-size: 2.5rem;">📚 Study Guide Generator</h1>
            <p style="font-size: 1.1rem; margin-top: 0.5rem; opacity: 0.95;">
                Create comprehensive study guides with detailed notes and practice questions
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    with st.form("study_guide_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            subject = st.text_input("Subject *", placeholder="e.g., Biology, World History")
            topic = st.text_input("Topic *", placeholder="e.g., Cell Structure, World War II")
            grade_level = st.text_input("Grade Level *", placeholder="e.g., Grade 10")
        
        with col2:
            include_diagrams = st.checkbox("Include Diagram Descriptions", value=True)
            include_practice = st.checkbox("Include Practice Questions", value=True)
            focus_areas = st.text_area("Focus Areas (optional)", placeholder="Specific concepts to emphasize")
        
        submitted = st.form_submit_button("🎯 Generate Study Guide", use_container_width=True)
        
        if submitted:
            if not subject or not topic or not grade_level:
                st.error("⚠️ Please fill in all required fields (marked with *)")
            else:
                with st.spinner("✨ Generating your study guide..."):
                    try:
                        study_guide = st.session_state.assistant.create_study_guide(
                            subject=subject,
                            topic=topic,
                            grade_level=grade_level
                        )
                        
                        st.session_state.generated_content = study_guide
                        st.session_state.generation_history.append({
                            "type": "Study Guide",
                            "title": f"{subject}: {topic}",
                            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "content": study_guide
                        })
                        
                        st.success("✅ Study guide generated successfully!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
    
    # Display generated content
    if st.session_state.generated_content:
        st.markdown("---")
        st.markdown("### 📄 Generated Study Guide")
        
        with st.expander("👁️ Preview", expanded=True):
            st.markdown(st.session_state.generated_content.to_markdown())
        
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                "📥 Download Markdown",
                st.session_state.generated_content.to_markdown(),
                file_name=f"study_guide_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
                mime="text/markdown"
            )

elif selected == "📝 Assignments":
    st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 2rem; border-radius: 15px; color: white; margin-bottom: 2rem;">
            <h1 style="margin: 0; font-size: 2.5rem;">📝 Assignment Generator</h1>
            <p style="font-size: 1.1rem; margin-top: 0.5rem; opacity: 0.95;">
                Create comprehensive assignments with detailed rubrics and requirements
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    with st.form("assignment_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            title = st.text_input("Assignment Title *", placeholder="e.g., Shakespeare Analysis Essay")
            assignment_type = st.selectbox(
                "Assignment Type *",
                ["essay", "project", "research", "problem_set", "presentation", "lab_report"]
            )
            subject = st.text_input("Subject *", placeholder="e.g., English Literature")
        
        with col2:
            grade_level = st.text_input("Grade Level *", placeholder="e.g., Grade 11")
            total_points = st.number_input("Total Points", min_value=10, max_value=1000, value=100)
            estimated_time = st.text_input("Estimated Time", value="1 week")
        
        description = st.text_area("Assignment Description (optional)", placeholder="Provide context and requirements")
        
        submitted = st.form_submit_button("🎯 Generate Assignment", use_container_width=True)
        
        if submitted:
            if not title or not subject or not grade_level:
                st.error("⚠️ Please fill in all required fields (marked with *)")
            else:
                with st.spinner("✨ Generating your assignment..."):
                    try:
                        assignment = st.session_state.assistant.create_assignment(
                            title=title,
                            assignment_type=assignment_type,
                            subject=subject,
                            grade_level=grade_level,
                            total_points=total_points
                        )
                        
                        st.session_state.generated_content = assignment
                        st.session_state.generation_history.append({
                            "type": "Assignment",
                            "title": title,
                            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "content": assignment
                        })
                        
                        st.success("✅ Assignment generated successfully!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
    
    # Display generated content
    if st.session_state.generated_content:
        st.markdown("---")
        st.markdown("### 📄 Generated Assignment")
        
        with st.expander("👁️ Preview", expanded=True):
            st.markdown(st.session_state.generated_content.to_markdown())
        
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                "📥 Download Markdown",
                st.session_state.generated_content.to_markdown(),
                file_name=f"assignment_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
                mime="text/markdown"
            )

elif selected == "Smart Adaptation":
    st.markdown('## ⭐ Smart Lesson Adaptation <span class="creative-badge">CREATIVE FEATURE</span>', unsafe_allow_html=True)
    
    st.info("🎯 **Our Creative Feature**: Automatically differentiate lessons for below-grade, at-grade, and above-grade learners!")
    
    with st.form("adaptation_form"):
        st.markdown("### 📖 Base Lesson Information")
        col1, col2 = st.columns(2)
        
        with col1:
            subject = st.text_input("Subject *", placeholder="e.g., Science, Mathematics")
            topic = st.text_input("Topic *", placeholder="e.g., Photosynthesis, Algebra")
            grade_level = st.text_input("Grade Level *", placeholder="e.g., Grade 7")
        
        with col2:
            duration = st.text_input("Duration", value="60 minutes")
            target_levels = st.multiselect(
                "Target Learning Levels *",
                ["below", "at", "above"],
                default=["below", "at", "above"]
            )
        
        st.markdown("### 🎨 Adaptation Options")
        col3, col4 = st.columns(2)
        
        with col3:
            include_multi_sensory = st.checkbox("Include Multi-Sensory Alternatives", value=True)
            include_assessments = st.checkbox("Include Formative Assessments", value=True)
        
        with col4:
            scaffolding_level = st.select_slider("Scaffolding Intensity (for below level)", options=["Light", "Medium", "Heavy"], value="Medium")
            enrichment_level = st.select_slider("Enrichment Depth (for above level)", options=["Light", "Medium", "Heavy"], value="Medium")
        
        submitted = st.form_submit_button("✨ Generate Adapted Lessons", use_container_width=True)
        
        if submitted:
            if not subject or not topic or not grade_level or not target_levels:
                st.error("⚠️ Please fill in all required fields (marked with *)")
            else:
                with st.spinner("✨ Generating differentiated lessons... This may take a moment."):
                    try:
                        # Generate base lesson first
                        base_lesson = st.session_state.assistant.generate_lesson_plan(
                            subject=subject,
                            topic=topic,
                            grade_level=grade_level,
                            duration=duration
                        )
                        
                        # Determine target level for adaptation
                        if len(target_levels) == 3:
                            target = "all"
                        elif len(target_levels) == 1:
                            target = target_levels[0]
                        else:
                            target = "all"  # Default to all if multiple selected
                        
                        # Adapt the lesson
                        adapted_lessons = st.session_state.assistant.adapt_lesson(
                            base_lesson,
                            target_level=target
                        )
                        
                        st.session_state.generated_content = adapted_lessons
                        st.session_state.generation_history.append({
                            "type": "Adapted Lessons",
                            "title": f"{subject}: {topic} (Differentiated)",
                            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "content": adapted_lessons
                        })
                        
                        st.success("✅ Adapted lessons generated successfully!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
    
    # Display generated content
    if st.session_state.generated_content and isinstance(st.session_state.generated_content, dict):
        st.markdown("---")
        st.markdown("### 📚 Differentiated Lesson Versions")
        
        # Create tabs for each level
        if len(st.session_state.generated_content) > 0:
            tabs = st.tabs([f"📘 {level.upper()} Level" for level in st.session_state.generated_content.keys()])
            
            for idx, (level, lesson) in enumerate(st.session_state.generated_content.items()):
                with tabs[idx]:
                    if level == "below":
                        st.info("🎯 **Extra Support Version**: Includes scaffolding, visual aids, and simplified vocabulary")
                    elif level == "at":
                        st.info("🎯 **Standard Version**: Original content at grade level")
                    elif level == "above":
                        st.info("🎯 **Enrichment Version**: Includes advanced challenges and research components")
                    
                    with st.expander("👁️ Preview", expanded=True):
                        st.markdown(lesson.to_markdown())
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.download_button(
                            f"📥 Download {level.title()} Level",
                            lesson.to_markdown(),
                            file_name=f"lesson_{level}_level_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
                            mime="text/markdown",
                            key=f"download_{level}"
                        )

elif selected == "History":
    st.markdown("## 🕒 Generation History")
    
    if not st.session_state.generation_history:
        st.info("📭 No content generated yet. Start creating something amazing!")
    else:
        st.markdown(f"**Total Items:** {len(st.session_state.generation_history)}")
        
        # Display history in reverse chronological order
        for idx, item in enumerate(reversed(st.session_state.generation_history)):
            with st.expander(f"📌 {item['type']}: {item['title']} - {item['timestamp']}"):
                st.markdown(f"**Type:** {item['type']}")
                st.markdown(f"**Generated:** {item['timestamp']}")
                
                # Show preview based on content type
                if isinstance(item['content'], dict):
                    st.markdown("**Differentiated Lessons:**")
                    for level in item['content'].keys():
                        st.markdown(f"- {level.title()} Level")
                else:
                    st.markdown("**Preview:**")
                    preview_text = str(item['content'])[:500] + "..." if len(str(item['content'])) > 500 else str(item['content'])
                    st.text(preview_text)
        
        # Clear history button
        if st.button("🗑️ Clear History", type="secondary"):
            st.session_state.generation_history = []
            st.rerun()

elif selected == "📊 Analytics":
    st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 2rem; border-radius: 15px; color: white; margin-bottom: 2rem;">
            <h1 style="margin: 0; font-size: 2.5rem;">📊 Usage Analytics</h1>
            <p style="font-size: 1.1rem; margin-top: 0.5rem; opacity: 0.95;">
                Track your content generation activity and insights
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # Summary metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
            <div class="feature-card">
                <div style="font-size: 2rem; text-align: center;">📝</div>
                <div class="stat-number" style="text-align: center;">{}</div>
                <p style="text-align: center; color: #6c757d; margin: 0;">Total Generated</p>
            </div>
        """.format(len(st.session_state.generation_history)), unsafe_allow_html=True)
    
    with col2:
        lesson_count = sum(1 for item in st.session_state.generation_history if "Lesson" in item.get('type', ''))
        st.markdown("""
            <div class="feature-card">
                <div style="font-size: 2rem; text-align: center;">📖</div>
                <div class="stat-number" style="text-align: center;">{}</div>
                <p style="text-align: center; color: #6c757d; margin: 0;">Lesson Plans</p>
            </div>
        """.format(lesson_count), unsafe_allow_html=True)
    
    with col3:
        quiz_count = sum(1 for item in st.session_state.generation_history if "Quiz" in item.get('type', ''))
        st.markdown("""
            <div class="feature-card">
                <div style="font-size: 2rem; text-align: center;">❓</div>
                <div class="stat-number" style="text-align: center;">{}</div>
                <p style="text-align: center; color: #6c757d; margin: 0;">Quizzes</p>
            </div>
        """.format(quiz_count), unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
            <div class="feature-card">
                <div style="font-size: 2rem; text-align: center;">⭐</div>
                <div class="stat-number" style="text-align: center;">{}</div>
                <p style="text-align: center; color: #6c757d; margin: 0;">This Session</p>
            </div>
        """.format(st.session_state.generation_count), unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Content breakdown
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📈 Content Types Breakdown")
        if st.session_state.generation_history:
            content_types = {}
            for item in st.session_state.generation_history:
                content_type = item.get('type', 'Unknown')
                content_types[content_type] = content_types.get(content_type, 0) + 1
            
            for content_type, count in sorted(content_types.items(), key=lambda x: x[1], reverse=True):
                percentage = (count / len(st.session_state.generation_history)) * 100
                st.markdown(f"""
                    <div class="feature-card">
                        <div style="display: flex; justify-content: space-between; align-items: center;">
                            <span style="font-weight: 600;">{content_type}</span>
                            <span style="font-size: 1.5rem; color: #667eea;">{count}</span>
                        </div>
                        <div style="background: #e9ecef; border-radius: 10px; height: 8px; margin-top: 0.5rem;">
                            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                                        width: {percentage}%; height: 100%; border-radius: 10px;"></div>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
        else:
            st.info("📭 No data available yet. Start generating content!")
    
    with col2:
        st.markdown("### 🕒 Recent Activity Timeline")
        if st.session_state.generation_history:
            for item in list(reversed(st.session_state.generation_history))[:10]:
                st.markdown(f"""
                    <div class="feature-card" style="padding: 1rem;">
                        <div style="display: flex; align-items: center; gap: 1rem;">
                            <div style="font-size: 2rem;">
                                {'📖' if 'Lesson' in item['type'] else '❓' if 'Quiz' in item['type'] else '📚' if 'Study' in item['type'] else '📝'}
                            </div>
                            <div style="flex: 1;">
                                <div style="font-weight: 600; color: #667eea;">{item['title']}</div>
                                <div style="font-size: 0.85rem; color: #6c757d;">{item['timestamp']}</div>
                            </div>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
        else:
            st.info("📭 No activity yet")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Achievement section
    st.markdown("### 🏆 Achievements")
    achievements = []
    
    if len(st.session_state.generation_history) >= 1:
        achievements.append(("🎯", "First Steps", "Generated your first content"))
    if len(st.session_state.generation_history) >= 5:
        achievements.append(("⭐", "Getting Started", "Generated 5+ items"))
    if len(st.session_state.generation_history) >= 10:
        achievements.append(("🚀", "Content Creator", "Generated 10+ items"))
    if lesson_count >= 5:
        achievements.append(("📖", "Lesson Master", "Created 5+ lesson plans"))
    if quiz_count >= 5:
        achievements.append(("❓", "Quiz Wizard", "Generated 5+ quizzes"))
    
    if achievements:
        cols = st.columns(len(achievements))
        for idx, (emoji, title, desc) in enumerate(achievements):
            with cols[idx]:
                st.markdown(f"""
                    <div class="gradient-card" style="padding: 1.5rem; text-align: center;">
                        <div style="font-size: 3rem;">{emoji}</div>
                        <h4 style="margin: 0.5rem 0;">{title}</h4>
                        <p style="font-size: 0.85rem; opacity: 0.9; margin: 0;">{desc}</p>
                    </div>
                """, unsafe_allow_html=True)
    else:
        st.info("🎯 Start creating content to unlock achievements!")

elif selected == "⚙️ Settings":
    st.markdown("## ⚙️ Settings")
    
    st.markdown("### 🤖 AI Provider Configuration")
    
    provider = st.selectbox(
        "Select AI Provider",
        ["mock", "openai", "anthropic"],
        index=0,
        help="Mock provider is for development/testing"
    )
    
    if provider == "openai":
        st.info("💡 To use OpenAI, install: `pip install openai` and set your API key in `.env`")
        api_key = st.text_input("OpenAI API Key", type="password", placeholder="sk-...")
        model = st.selectbox("Model", ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo"])
    elif provider == "anthropic":
        st.info("💡 To use Anthropic, install: `pip install anthropic` and set your API key in `.env`")
        api_key = st.text_input("Anthropic API Key", type="password", placeholder="sk-ant-...")
        model = st.selectbox("Model", ["claude-3-sonnet-20240229", "claude-3-opus-20240229"])
    else:
        st.success("✓ Using Mock Provider - Great for testing!")
    
    st.markdown("---")
    st.markdown("### 🎨 Content Generation Settings")
    
    col1, col2 = st.columns(2)
    with col1:
        default_duration = st.text_input("Default Lesson Duration", value="45 minutes")
        default_questions = st.number_input("Default Quiz Questions", min_value=5, max_value=50, value=10)
    
    with col2:
        cache_enabled = st.checkbox("Enable Caching", value=True)
        include_standards = st.checkbox("Include Learning Standards", value=False)
    
    st.markdown("---")
    st.markdown("### 📊 Cache Management")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("🗑️ Clear Cache"):
            try:
                st.session_state.assistant.clear_cache()
                st.success("✓ Cache cleared successfully!")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    
    with col2:
        if st.button("🔄 Reset Session"):
            st.session_state.generated_content = None
            st.success("✓ Session reset!")
    
    st.markdown("---")
    st.markdown("### ℹ️ About")
    st.markdown("""
    **Educational Content Assistant v0.1.0**
    
    An AI-powered tool for generating educational content with smart lesson adaptation capabilities.
    
    - 🌟 **Creative Feature**: Smart Lesson Adaptation Engine
    - 📚 Generate lesson plans, quizzes, study guides, and assignments
    - 🎯 Differentiate content automatically
    - 💾 Cache results for faster generation
    
    [GitHub Repository](https://github.com/Adithyan-Suresh-05/educational-content-assistant)
    """)

# Footer
st.markdown("---")
st.markdown(
    '<div style="text-align: center; color: #666; padding: 1rem;">Made with ❤️ for Educators | Educational Content Assistant v0.1.0</div>',
    unsafe_allow_html=True
)
