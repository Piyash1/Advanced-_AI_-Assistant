# 🤖 AI Agent - Advanced AI Assistant

A powerful, feature-rich AI agent built with Google's Gemini API. This project provides a structured, modular architecture for AI conversation management with advanced features like personas, streaming, export capabilities, and more.

## ✨ Features

### Core Capabilities
- 💬 **Multi-turn Conversations** - Maintain context across conversation turns
- 📝 **Conversation History** - Full conversation tracking and management
- 🎭 **System Personas** - Switch between different AI personalities
- 🤖 **Multiple Models** - Switch between different Gemini models
- 💾 **Export Conversations** - Save chats in JSON, Markdown, or TXT formats
- 📊 **Token Tracking** - Monitor API usage and costs
- 🔄 **Streaming Responses** - Real-time response streaming (future enhancement)

### Available Personas
- **default** - General helpful AI assistant
- **developer** - Expert software developer for coding questions
- **teacher** - Patient teacher for explaining concepts
- **creative** - Creative writer and thinker
- **analyst** - Data analyst and researcher
- **mentor** - Professional mentor and guide

### Available Models
- **flash** - Gemini 2.5 Flash (default, fast)
- **pro** - Gemini 2.5 Pro (more capable)
- **flash-8b** - Gemini 2.0 Flash Experimental (smallest)

## 📁 Project Structure

```
AI Agent/
├── main.py          # Entry point
├── config.py        # Configuration and constants
├── agent.py         # Enhanced AIAgent class
├── cli.py           # CLI interface and commands
├── pyproject.toml   # Project dependencies
└── README.md        # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.12+
- Google API Key (Gemini API)

### Installation

1. Clone or download this project
2. Install dependencies:
```bash
pip install google-genai python-dotenv
```

Or using uv:
```bash
uv sync
```

3. Create a `.env` file in the project root:
```env
GEMINI_API_KEY=your_api_key_here
```

### Running the Agent

```bash
python main.py
```

## 💻 Usage

### Basic Commands

```
You: Hello, how are you?
🤖 AI: I'm doing great, thank you for asking!

You: stats
📊 Conversation Statistics:
  Total messages: 2
  User messages: 1
  Assistant messages: 1

You: save markdown
✓ Conversation saved to conversation_20240115_143022.md

You: exit
Goodbye! 👋
```

### Available Commands

| Command | Description |
|---------|-------------|
| `help` | Show available commands |
| `stats` | Display conversation statistics |
| `info` | Show agent info (model, persona, token usage) |
| `save [format]` | Save conversation (json/markdown/txt) |
| `clear` | Clear conversation history |
| `reset` | Reset agent (clear history and stats) |
| `model <name>` | Switch model (flash/pro/flash-8b) |
| `persona <name>` | Change persona |
| `exit` / `quit` | Exit the application |

### Examples

**Change Persona:**
```
You: persona developer
✓ Changed persona to: developer

You: How do I create a REST API?
🤖 AI: [Responds as a developer persona]
```

**Switch Model:**
```
You: model pro
✓ Switched to model: gemini-2.5-pro
```

**Save in Different Formats:**
```
You: save json     # Saves as JSON
You: save markdown # Saves as Markdown
You: save txt      # Saves as plain text
```

## 🏗️ Architecture

### Module Breakdown

**config.py**
- Model configurations
- System personas
- Export formats
- Default settings

**agent.py** (AIAgent class)
- Core chat functionality
- Conversation history management
- Token tracking
- Export capabilities
- Model/persona switching

**cli.py** (CLIRunner class)
- Command handling
- User interaction
- Input processing
- Error handling

**main.py**
- Entry point
- Error handling
- Clean startup/shutdown

## 📄 Export Formats

### JSON Format
Complete conversation data including metadata, stats, and full history.

### Markdown Format
Professional markdown export suitable for documentation or sharing.

### TXT Format
Simple plain text conversation log.

## 🔧 Advanced Usage

### Programmatic Usage

You can also use the AIAgent class programmatically:

```python
from agent import AIAgent

# Create agent with custom persona
agent = AIAgent(model="pro", persona="developer")

# Chat
response = agent.chat("Write a Python function")

# Get stats
stats = agent.get_stats()

# Save conversation
agent.save_conversation("my_chat.json", format="json")

# Change persona
agent.set_persona("teacher")
```

## 📊 Token Tracking

The agent automatically tracks token usage to help monitor API costs:
- Prompt tokens
- Response tokens
- Total tokens

View with `info` command.

## 🎯 Future Enhancements

- [ ] Streaming responses
- [ ] File upload and analysis
- [ ] Web search integration
- [ ] Voice input/output
- [ ] GUI interface
- [ ] Multi-agent coordination
- [ ] Tool/function calling
- [ ] RAG capabilities

## 📝 License

This project is open source and available for educational and personal use.

## 🙏 Acknowledgments

- Built with Google Gemini API
- Inspired by modern AI agent frameworks
- Structured for extensibility and maintainability

