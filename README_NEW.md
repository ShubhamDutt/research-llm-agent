<div align="center">

# 🔬 AI Research Agent

### *Intelligent Research Automation with LangChain & Composio*

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![LangChain](https://img.shields.io/badge/LangChain-0.1%2B-green.svg)](https://langchain.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.29%2B-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**An advanced AI-powered research agent that conducts comprehensive research on any topic, generates insightful questions, searches multiple sources, and compiles professional reports with Google Docs integration.**

[Features](#-features) • [Demo](#-demo) • [Installation](#-installation) • [Usage](#-usage) • [Architecture](#-architecture) • [Contributing](#-contributing)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Demo](#-demo)
- [Architecture](#-architecture)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [API Integration](#-api-integration)
- [Development](#-development)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)
- [Acknowledgments](#-acknowledgments)

---

## 🌟 Overview

The **AI Research Agent** is a sophisticated research automation tool built on top of LangChain's agent framework. It leverages large language models (OpenAI GPT or local Ollama models) combined with Composio's tool ecosystem to perform multi-source research, generate structured reports, and export findings to Google Docs.

### Why Use This Agent?

- **Save Time**: Automate hours of manual research into minutes
- **Comprehensive Coverage**: Search multiple sources simultaneously
- **Structured Output**: Get professional, well-organized reports
- **Flexible Models**: Use OpenAI's GPT models or run locally with Ollama
- **Easy Export**: Share findings directly via Google Docs

---

## ✨ Features

### 🤖 **AI-Powered Research**
- Supports **OpenAI GPT-4/GPT-3.5** and **local Ollama models** (Llama 2, Mistral, etc.)
- Intelligent question generation based on research topics
- Context-aware analysis and synthesis

### 🔍 **Multi-Source Search**
- Integration with **SerpAPI** (Google Search)
- Integration with **Tavily AI Search**
- Aggregates information from diverse, credible sources

### 📝 **Automatic Question Generation**
- Creates 3-10 relevant research questions
- Progressive depth from basic to advanced topics
- Covers multiple angles and perspectives

### 📊 **Professional Report Compilation**
- Executive summaries
- Structured findings by research question
- Analysis and insights section
- Proper citations and references

### 📄 **Google Docs Integration**
- One-click export to Google Docs
- Formatted, shareable documents
- Collaborative editing ready

### 🎨 **Modern Streamlit UI**
- Clean, intuitive interface
- Real-time progress tracking
- Configurable settings sidebar
- Download reports as Markdown

---

## 🎬 Demo

### Research Workflow

```mermaid
graph LR
    A[Enter Topic] --> B[Generate Questions]
    B --> C[Multi-Source Search]
    C --> D[Analyze & Synthesize]
    D --> E[Compile Report]
    E --> F[Export to Docs]
```

### Sample Output

**Topic**: "Impact of Generative AI on Healthcare"

**Generated Questions**:
1. How has generative AI evolved in healthcare diagnostics?
2. What are the current applications of generative AI in patient care?
3. What ethical challenges arise from AI-driven healthcare?
4. How does generative AI impact healthcare costs and efficiency?
5. What future developments are expected in AI-powered medicine?

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   Streamlit Frontend                    │
│              (User Interface & Controls)                │
└─────────────────────┬───────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────┐
│                  Research Agent Core                    │
│              (LangChain Agent Executor)                 │
└─────┬──────────────┬──────────────┬────────────────────┘
      │              │              │
      ▼              ▼              ▼
┌──────────┐  ┌─────────────┐  ┌──────────────┐
│   LLM    │  │  Composio   │  │    Tools     │
│ (GPT-4/  │  │  Toolset    │  │  - SerpAPI   │
│  Ollama) │  │             │  │  - Tavily    │
│          │  │             │  │  - Docs API  │
└──────────┘  └─────────────┘  └──────────────┘
```

### Technology Stack

- **Framework**: [LangChain](https://langchain.com/) - Agent orchestration
- **Frontend**: [Streamlit](https://streamlit.io/) - Web interface
- **Tools**: [Composio](https://composio.dev/) - Tool integrations
- **LLM**: OpenAI GPT-4 / Ollama (Llama 2, Mistral, etc.)
- **Search**: SerpAPI, Tavily AI
- **Export**: Google Docs API

---

## 🚀 Installation

### Prerequisites

- **Python 3.8+** installed
- **pip** package manager
- **API Keys**:
  - [Composio API Key](https://composio.dev) (Required)
  - [OpenAI API Key](https://platform.openai.com) (Required for GPT models)
  - OR [Ollama](https://ollama.ai) installed (For local models)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/ai-research-agent.git
cd ai-research-agent
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` with your API keys:

```env
# Required
COMPOSIO_API_KEY=your_composio_api_key_here

# For OpenAI Models
OPENAI_API_KEY=your_openai_api_key_here
MODEL_PROVIDER=openai
MODEL_NAME=gpt-4-turbo-preview

# OR for Local Models (Ollama)
# MODEL_PROVIDER=ollama
# MODEL_NAME=llama2
# OLLAMA_BASE_URL=http://localhost:11434
```

### Step 5: Connect Composio Integrations

```bash
# Login to Composio
composio login

# Connect required integrations
composio add googledocs
composio add serpapi
composio add tavily
```

---

## ⚙️ Configuration

### Using OpenAI Models

1. Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
2. Set in `.env`:
   ```env
   MODEL_PROVIDER=openai
   MODEL_NAME=gpt-4-turbo-preview  # or gpt-4, gpt-3.5-turbo
   OPENAI_API_KEY=sk-...
   ```

### Using Local Models (Ollama)

1. Install Ollama: https://ollama.ai
2. Pull a model:
   ```bash
   ollama pull llama2
   # or
   ollama pull mistral
   ```
3. Set in `.env`:
   ```env
   MODEL_PROVIDER=ollama
   MODEL_NAME=llama2
   OLLAMA_BASE_URL=http://localhost:11434
   ```

### Composio Tool Configuration

The agent uses these Composio actions:
- `SERPAPI_SEARCH` - Google search via SerpAPI
- `TAVILY_SEARCH` - AI-powered search via Tavily
- `GOOGLEDOCS_CREATE_DOCUMENT` - Create Google Docs
- `GOOGLEDOCS_UPDATE_DOCUMENT` - Update documents

Configure in `agent/tools_setup.py` to add/remove tools.

---

## 📖 Usage

### Running the Application

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

### Basic Workflow

1. **Enter Research Topic**
   - Type your topic in the input field
   - Example: "Impact of quantum computing on cryptography"

2. **Configure Settings** (Sidebar)
   - Select model provider (OpenAI/Ollama)
   - Choose specific model
   - Set number of research questions (1-10)

3. **Start Research**
   - Click "🚀 Start Research"
   - Wait for the agent to:
     - Generate questions
     - Search multiple sources
     - Compile findings

4. **Review Results**
   - View generated questions
   - Expand detailed findings
   - Read compiled report

5. **Export** (Optional)
   - Click "📄 Export to Google Docs"
   - Or download as Markdown file

### Command Line Usage (Advanced)

You can also use the agent programmatically:

```python
from agent import ResearchAgent
from dotenv import load_dotenv

load_dotenv()

# Initialize agent
agent = ResearchAgent(model_provider="openai", model_name="gpt-4")

# Conduct research
results = agent.conduct_full_research(
    topic="Renewable energy trends in 2024",
    num_questions=5
)

# Access results
print(results['report'])
```

---

## 📁 Project Structure

```
ai-research-agent/
│
├── app.py                      # Streamlit frontend application
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (create from .env.example)
├── .env.example               # Environment template
├── README.md                  # This file
│
├── agent/                     # Core agent logic
│   ├── __init__.py           # Package initialization
│   ├── research_agent.py     # Main ResearchAgent class
│   ├── tools_setup.py        # Composio tools configuration
│   └── prompts.py            # System prompts and templates
│
└── utils/                     # Utility functions
    ├── __init__.py           # Package initialization
    └── helpers.py            # Helper functions (formatting, validation)
```

### Key Files

- **`app.py`**: Streamlit UI and user interaction logic
- **`agent/research_agent.py`**: Core agent implementation with LangChain
- **`agent/tools_setup.py`**: Composio tool initialization and configuration
- **`agent/prompts.py`**: Detailed prompts for question generation and report compilation
- **`utils/helpers.py`**: Utility functions for formatting and validation

---

## 🔌 API Integration

### Composio Setup

1. **Sign up** at [composio.dev](https://composio.dev)
2. **Get API Key** from dashboard
3. **Connect Integrations**:
   ```bash
   composio add googledocs
   composio add serpapi
   composio add tavily
   ```

### Search Engine APIs

- **SerpAPI**: Provides Google search results
- **Tavily**: AI-optimized search for research

Both are managed through Composio - no separate API keys needed.

### Google Docs API

Managed through Composio's OAuth flow:
1. Run `composio add googledocs`
2. Authenticate with your Google account
3. Grant necessary permissions

---

## 🛠️ Development

### Running Tests

```bash
# Install dev dependencies
pip install pytest pytest-cov

# Run tests
pytest tests/

# With coverage
pytest --cov=agent --cov=utils tests/
```

### Code Style

```bash
# Install formatting tools
pip install black flake8 isort

# Format code
black .
isort .

# Lint
flake8 .
```

### Adding New Tools

Edit `agent/tools_setup.py`:

```python
def setup_composio_tools() -> List:
    toolset = ComposioToolSet(api_key=os.getenv("COMPOSIO_API_KEY"))
    
    tools = toolset.get_tools(
        actions=[
            Action.SERPAPI_SEARCH,
            Action.TAVILY_SEARCH,
            Action.YOUR_NEW_TOOL,  # Add here
        ]
    )
    return tools
```

### Customizing Prompts

Edit `agent/prompts.py` to modify:
- System prompts
- Question generation logic
- Report structure and formatting

---

## 🐛 Troubleshooting

### Common Issues

#### 1. **Import Errors**
```
ModuleNotFoundError: No module named 'agent'
```
**Solution**: Ensure you're running from the project root directory.

#### 2. **API Key Not Found**
```
Composio API key not found!
```
**Solution**: Check `.env` file exists and contains valid keys.

#### 3. **Dependency Conflicts**
```
ERROR: composio-langchain requires langchain-openai>=0.0.2.post1
```
**Solution**: Use flexible version constraints in `requirements.txt`:
```txt
langchain-openai>=0.0.2.post1
```

#### 4. **Ollama Connection Failed**
```
Error connecting to Ollama
```
**Solution**: 
- Ensure Ollama is running: `ollama serve`
- Check `OLLAMA_BASE_URL` in `.env`

#### 5. **Streamlit Port Already in Use**
```
Address already in use
```
**Solution**: Run on different port:
```bash
streamlit run app.py --server.port 8502
```

### Debug Mode

Enable verbose logging in `agent/research_agent.py`:

```python
agent_executor = AgentExecutor(
    agent=agent,
    tools=self.tools,
    verbose=True,  # Set to True for detailed logs
    max_iterations=10,
)
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Commit your changes**
   ```bash
   git commit -m "Add amazing feature"
   ```
4. **Push to the branch**
   ```bash
   git push origin feature/amazing-feature
   ```
5. **Open a Pull Request**

### Contribution Guidelines

- Follow PEP 8 style guidelines
- Add tests for new features
- Update documentation as needed
- Keep commits atomic and well-described

### Areas for Contribution

- [ ] Add more search engine integrations
- [ ] Implement caching for repeated queries
- [ ] Add support for PDF export
- [ ] Create unit tests
- [ ] Add multilingual support
- [ ] Improve error handling
- [ ] Add research history tracking

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2024 AI Research Agent Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---

## 🙏 Acknowledgments

### Built With

- **[LangChain](https://langchain.com/)** - Framework for building LLM applications
- **[Composio](https://composio.dev/)** - Tool integration platform
- **[Streamlit](https://streamlit.io/)** - Web app framework
- **[OpenAI](https://openai.com/)** - GPT language models
- **[Ollama](https://ollama.ai/)** - Local LLM runtime

### Inspiration

- Research automation workflows
- Academic literature review tools
- Business intelligence platforms

### Special Thanks

- LangChain community for excellent documentation
- Composio team for seamless tool integrations
- Streamlit for making Python web apps accessible

---

## 📞 Support & Contact

- **Issues**: [GitHub Issues](https://github.com/yourusername/ai-research-agent/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/ai-research-agent/discussions)
- **Email**: your.email@example.com

---

## 🗺️ Roadmap

### Version 1.0 (Current)
- ✅ Basic research workflow
- ✅ Multi-source search
- ✅ Google Docs export
- ✅ Streamlit UI

### Version 1.1 (Planned)
- [ ] Research history and caching
- [ ] PDF export functionality
- [ ] Advanced filtering options
- [ ] Batch research mode

### Version 2.0 (Future)
- [ ] Multi-agent collaboration
- [ ] Custom tool creation
- [ ] API endpoints (FastAPI)
- [ ] Database integration
- [ ] User authentication

---

<div align="center">

**Made with ❤️ by the AI Research Agent Team**

⭐ Star this repo if you find it useful!

[Report Bug](https://github.com/yourusername/ai-research-agent/issues) • [Request Feature](https://github.com/yourusername/ai-research-agent/issues) • [Documentation](https://github.com/yourusername/ai-research-agent/wiki)

</div>
