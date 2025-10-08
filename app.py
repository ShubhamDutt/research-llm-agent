"""Streamlit frontend for AI Research Agent."""

import streamlit as st
import os
from dotenv import load_dotenv
from agent import ResearchAgent
from utils import format_research_output, validate_api_keys

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        font-weight: bold;
        padding: 0.5rem 1rem;
        border-radius: 0.5rem;
    }
    .stButton>button:hover {
        background-color: #1557a0;
    }
    .research-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)


def initialize_session_state():
    """Initialize session state variables."""
    if 'research_results' not in st.session_state:
        st.session_state.research_results = None
    if 'agent' not in st.session_state:
        st.session_state.agent = None


def sidebar_config():
    """Configure sidebar with settings."""
    st.sidebar.title("⚙️ Configuration")
    
    # API Key validation
    st.sidebar.subheader("API Keys Status")
    api_status = validate_api_keys()
    
    st.sidebar.write("✅ Composio API" if api_status['composio'] else "❌ Composio API")
    st.sidebar.write("✅ OpenAI API" if api_status['openai'] else "❌ OpenAI API")
    
    st.sidebar.markdown("---")
    
    # Model selection
    st.sidebar.subheader("Model Settings")
    model_provider = st.sidebar.selectbox(
        "Model Provider",
        ["openai", "ollama"],
        index=0 if os.getenv("MODEL_PROVIDER", "openai") == "openai" else 1
    )
    
    if model_provider == "openai":
        model_name = st.sidebar.selectbox(
            "Model",
            ["gpt-4-turbo-preview", "gpt-4", "gpt-3.5-turbo"],
            index=0
        )
    else:
        model_name = st.sidebar.text_input(
            "Ollama Model",
            value=os.getenv("MODEL_NAME", "llama2")
        )
    
    st.sidebar.markdown("---")
    
    # Research settings
    st.sidebar.subheader("Research Settings")
    num_questions = st.sidebar.slider(
        "Number of Research Questions",
        min_value=1,
        max_value=10,
        value=3
    )
    
    return model_provider, model_name, num_questions


def main():
    """Main application."""
    initialize_session_state()
    
    # Header
    st.markdown('<div class="main-header">🔬 AI Research Agent</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="sub-header">Conduct comprehensive research on any topic with AI-powered analysis</div>',
        unsafe_allow_html=True
    )
    
    # Sidebar configuration
    model_provider, model_name, num_questions = sidebar_config()
    
    # Main content
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📝 Research Topic")
        topic = st.text_input(
            "Enter your research topic",
            placeholder="e.g., Impact of AI on healthcare, Climate change solutions, etc.",
            label_visibility="collapsed"
        )
        
        st.markdown("---")
        
        # Action buttons
        btn_col1, btn_col2, btn_col3 = st.columns(3)
        
        with btn_col1:
            start_research = st.button("🚀 Start Research", use_container_width=True)
        
        with btn_col2:
            export_docs = st.button("📄 Export to Google Docs", use_container_width=True, 
                                   disabled=st.session_state.research_results is None)
        
        with btn_col3:
            clear_results = st.button("🗑️ Clear Results", use_container_width=True)
    
    with col2:
        st.subheader("ℹ️ How it works")
        st.markdown("""
        1. **Enter Topic**: Provide your research topic
        2. **Generate Questions**: AI creates relevant research questions
        3. **Search & Analyze**: Agent searches multiple sources
        4. **Compile Report**: Professional report generated
        5. **Export**: Save to Google Docs (optional)
        """)
    
    # Handle button actions
    if clear_results:
        st.session_state.research_results = None
        st.session_state.agent = None
        st.rerun()
    
    if start_research:
        if not topic:
            st.error("Please enter a research topic!")
        else:
            # Validate API keys
            api_status = validate_api_keys()
            if not api_status['composio']:
                st.error("❌ Composio API key not found! Please set COMPOSIO_API_KEY in .env file")
                return
            
            if model_provider == "openai" and not api_status['openai']:
                st.error("❌ OpenAI API key not found! Please set OPENAI_API_KEY in .env file")
                return
            
            # Initialize agent
            with st.spinner("Initializing research agent..."):
                try:
                    st.session_state.agent = ResearchAgent(
                        model_provider=model_provider,
                        model_name=model_name
                    )
                except Exception as e:
                    st.error(f"Error initializing agent: {str(e)}")
                    return
            
            # Conduct research
            with st.spinner(f"Conducting research on '{topic}'... This may take a few minutes."):
                try:
                    results = st.session_state.agent.conduct_full_research(
                        topic=topic,
                        num_questions=num_questions
                    )
                    st.session_state.research_results = results
                    st.success("✅ Research completed successfully!")
                except Exception as e:
                    st.error(f"Error during research: {str(e)}")
                    return
    
    if export_docs and st.session_state.research_results:
        with st.spinner("Exporting to Google Docs..."):
            try:
                doc_result = st.session_state.agent.export_to_google_docs(
                    report=st.session_state.research_results['report'],
                    title=f"Research Report: {st.session_state.research_results['topic']}"
                )
                st.success(f"✅ Exported to Google Docs: {doc_result}")
            except Exception as e:
                st.error(f"Error exporting to Google Docs: {str(e)}")
    
    # Display results
    if st.session_state.research_results:
        st.markdown("---")
        st.header("📊 Research Results")
        
        results = st.session_state.research_results
        
        # Topic
        st.subheader(f"Topic: {results['topic']}")
        
        # Research Questions
        st.markdown("### 🎯 Research Questions")
        for i, question in enumerate(results['questions'], 1):
            st.markdown(f"**{i}.** {question}")
        
        # Findings
        st.markdown("### 🔍 Detailed Findings")
        for question, finding in results['findings'].items():
            with st.expander(f"📌 {question}"):
                st.markdown(finding)
        
        # Compiled Report
        st.markdown("### 📄 Compiled Report")
        st.markdown('<div class="research-card">', unsafe_allow_html=True)
        st.markdown(results['report'])
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Download option
        st.download_button(
            label="💾 Download Report (Markdown)",
            data=format_research_output(results),
            file_name=f"research_report_{results['topic'].replace(' ', '_')}.md",
            mime="text/markdown"
        )


if __name__ == "__main__":
    main()