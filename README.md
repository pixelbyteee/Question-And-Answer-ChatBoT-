# 🤖 Pro Q&A ChatBot with Ollama & LangChain

<div align="center">

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![LangChain](https://img.shields.io/badge/LangChain-Latest-green.svg)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

</div>

A beautifully designed, highly configurable Q&A chatbot built with **Streamlit** and **LangChain**, powered by local language models running through **Ollama**. This project provides a sleek, modern interface for interacting with various open-source LLMs right from your machine.

## ✨ Key Features

- 🔄 **Multiple Model Support**: Seamlessly switch between different Ollama models like `gemma`, `llama3`, `mistral`, and `phi3`
- ⚙️ **Real-time Parameter Tuning**: Interactively adjust Temperature and Max Tokens from the sidebar to control the AI's creativity and response length
- 💬 **Persistent Chat History**: Your conversation is stored in the session, allowing for context-aware follow-up questions
- 🎨 **Sleek, Modern UI**: Custom CSS provides a clean, professional look with distinct chat bubbles, a polished sidebar, and a responsive layout
- 📊 **LangSmith Integration**: Optional tracing with LangSmith for debugging and monitoring your LLM application's performance
- ⚡ **Efficient Caching**: The LangChain pipeline is cached to prevent re-initialization on every interaction, making the app faster
- 🚀 **Easy Setup**: Get up and running in a few simple steps with a clear and concise setup guide
- 🔒 **Secure Configuration**: Environment variables are used to keep API keys and sensitive data secure

## 🛠️ Tech Stack

| Technology | Purpose | Version |
|------------|---------|---------|
| ![Streamlit](https://img.shields.io/badge/-Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white) | Web Framework | Latest |
| ![LangChain](https://img.shields.io/badge/-LangChain-121212?style=flat&logo=chainlink&logoColor=white) | LLM Orchestration | Latest |
| ![Ollama](https://img.shields.io/badge/-Ollama-000000?style=flat&logo=llama&logoColor=white) | Local LLM Hosting | Latest |
| ![Python](https://img.shields.io/badge/-Python-3776AB?style=flat&logo=python&logoColor=white) | Programming Language | 3.9+ |
| ![dotenv](https://img.shields.io/badge/-dotenv-ECD53F?style=flat&logo=dotenv&logoColor=black) | Environment Management | Latest |

## 📸 Screenshots

<div align="center">
   <!-- Place your screenshot at assets/chatbot_screenshot.png -->
   <img src="assets/Screenshot 2025-10-01 010710.png" alt="Chatbot Interface" width="80%"/>
   <p><em>Modern, responsive chatbot interface with real-time parameter controls</em></p>
</div>

## 🚀 Getting Started

Follow these instructions to set up and run the project on your local machine.

### 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.9+**: [Download Python](https://www.python.org/downloads/)
- **Ollama**: [Install Ollama](https://ollama.ai/) - Required for running local language models
- **Git**: [Download Git](https://git-scm.com/downloads) - For cloning the repository

### 📥 Installation

#### 1. Clone the Repository

```bash
git clone https://github.com/your-username/pro-chatbot.git
cd pro-chatbot
```

#### 2. Set Up Virtual Environment

**Windows:**
```powershell
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

#### 3. Install Dependencies

```bash
pip install -r requirement.txt
```

> **Note**: Make sure your `requirement.txt` includes:
> ```
> streamlit
> langchain-community
> langchain-core
> python-dotenv
> langchain-ollama
> ```

#### 4. Environment Configuration

1. **Create `.env` file** by copying the example:
   ```bash
   cp .env.example .env
   ```

2. **Configure your API keys** in the `.env` file:
   ```env
   # OpenAI Configuration (Optional)
   OPENAI_API_KEY="your_openai_api_key_here"
   
   # LangChain Configuration (Optional - for tracing)
   LANGCHAIN_API_KEY="your_langchain_api_key_here"
   LANGCHAIN_PROJECT="your_project_name_here"
   
   # Hugging Face Configuration (Optional)
   HF_TOKEN="your_huggingface_token_here"
   
   # GROQ Configuration (Optional)
   GROQ_API_KEY="your_groq_api_key_here"
   ```

> **🔒 Security Note**: Never commit your `.env` file to version control. It's already included in `.gitignore`.

#### 5. Ollama Model Setup

1. **Start Ollama** application on your system

2. **Pull required models**:
   ```bash
   # Pull Llama 3 (Recommended)
   ollama pull llama3
   
   # Pull other models (Optional)
   ollama pull gemma:2b
   ollama pull mistral
   ollama pull phi3
   ```

3. **Verify models are available**:
   ```bash
   ollama list
   ```

#### 6. Launch the Application

```bash
streamlit run app.py
```

🎉 **That's it!** Your browser should automatically open to `http://localhost:8501` with the chatbot interface.

## ⚙️ Configuration & Architecture

### 📁 Project Structure

```
pro-chatbot/
├── 📄 app.py                 # Main Streamlit application
├── 📄 app2.py                # Secondary application (alternative version)
├── 📄 requirement.txt        # Python dependencies
├── 📄 README.md              # Project documentation
├── 📄 .env                   # Environment variables (not in repo)
├── 📄 .env.example           # Environment template
├── 📄 .gitignore             # Git ignore rules
└── 📁 venv/                  # Virtual environment (not in repo)
```

### 🧩 Code Architecture

The `app.py` script is organized into clear, modular sections:

#### 🔧 **SETUP Section**
- Imports required libraries and modules
- Loads environment variables from the `.env` file
- Configures optional LangSmith tracing for debugging

#### 🎨 **PAGE CONFIG & CSS**
- Sets browser tab title and favicon
- Injects custom CSS for modern UI styling
- Creates responsive design with custom chat bubbles

#### 📝 **PROMPT TEMPLATE**
- Defines the structure of prompts sent to the language model
- Separates system instructions from user queries
- Ensures consistent model behavior

#### 🔄 **RESPONSE GENERATOR**
- `init_chain()`: Cached function that initializes the LangChain pipeline (Prompt → LLM → Parser)
- `generate_response()`: Processes user input and returns AI-generated responses
- Caching prevents heavy object recreation on every interaction

#### 🎛️ **SIDEBAR CONFIGURATION**
- Interactive widgets for model selection
- Real-time parameter tuning (Temperature, Max Tokens)
- Chat history reset functionality

#### 💬 **MAIN APP INTERFACE**
- Handles chat history display and management
- Processes new user input
- Manages session state for persistent conversations

#### 🏷️ **FOOTER**
- Displays attribution and branding

### 🔧 Configuration Options

| Parameter | Description | Default | Range |
|-----------|-------------|---------|-------|
| **Model** | Ollama model to use | `llama3` | `gemma`, `llama3`, `mistral`, `phi3` |
| **Temperature** | Controls response creativity | `0.7` | `0.0 - 1.0` |
| **Max Tokens** | Maximum response length | `300` | `50 - 500` |

### 🐛 Troubleshooting

#### Common Issues and Solutions

**1. Ollama Connection Error**
```bash
# Check if Ollama is running
ollama list

# Restart Ollama service
ollama serve
```

**2. Model Not Found**
```bash
# Pull the required model
ollama pull llama3
```

**3. Port Already in Use**
```bash
# Run on different port
streamlit run app.py --server.port 8502
```

**4. Environment Variables Not Loading**
- Ensure `.env` file is in the project root
- Check that variable names match exactly
- Restart the application after changes

## 🤝 Contributing

We welcome contributions! Whether you're fixing bugs, adding features, or improving documentation, your help is appreciated.

### 🔄 How to Contribute

1. **🍴 Fork the Repository**
   ```bash
   # Click the 'Fork' button on GitHub, then clone your fork
   git clone https://github.com/your-username/pro-chatbot.git
   cd pro-chatbot
   ```

2. **🌿 Create a Feature Branch**
   ```bash
   git checkout -b feature/AmazingFeature
   ```

3. **💻 Make Your Changes**
   - Follow the existing code style
   - Add comments for complex logic
   - Test your changes thoroughly

4. **✅ Commit Your Changes**
   ```bash
   git add .
   git commit -m "Add some AmazingFeature"
   ```

5. **📤 Push to Your Branch**
   ```bash
   git push origin feature/AmazingFeature
   ```

6. **🔄 Open a Pull Request**
   - Go to the original repository on GitHub
   - Click "New Pull Request"
   - Provide a clear description of your changes

### 📝 Contribution Guidelines

- **Code Style**: Follow PEP 8 for Python code
- **Documentation**: Update README.md if you add new features
- **Testing**: Test your changes with different Ollama models
- **Commits**: Use clear, descriptive commit messages

### 💡 Ideas for Contributions

- 🎨 UI/UX improvements
- 🤖 Support for additional Ollama models
- 📊 Enhanced analytics and metrics
- 🔧 Performance optimizations
- 📱 Mobile-responsive design improvements
- 🌐 Internationalization support

