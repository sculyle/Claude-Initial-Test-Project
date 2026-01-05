# Claude Terminal Chat

A simple Python CLI tool to chat with Claude directly from your terminal.

## Prerequisites

- Python 3.7 or higher
- An Anthropic API key (get one from https://console.anthropic.com/)

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install directly:

```bash
pip install anthropic
```

### 2. Set Your API Key

Set your Anthropic API key as an environment variable:

**Linux/macOS:**
```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

**Windows (Command Prompt):**
```cmd
set ANTHROPIC_API_KEY=your-api-key-here
```

**Windows (PowerShell):**
```powershell
$env:ANTHROPIC_API_KEY='your-api-key-here'
```

To make it permanent, add it to your shell configuration file (`.bashrc`, `.zshrc`, etc.):

```bash
echo 'export ANTHROPIC_API_KEY="your-api-key-here"' >> ~/.bashrc
source ~/.bashrc
```

### 3. Make the Script Executable (Linux/macOS)

```bash
chmod +x claude_terminal_chat.py
```

## Usage

Run the chat application:

```bash
python3 claude_terminal_chat.py
```

Or if you made it executable:

```bash
./claude_terminal_chat.py
```

### Example Conversation

```
============================================================
Claude Terminal Chat
============================================================
Type your messages and press Enter to send.
Type 'quit' or 'exit' to end the conversation.
============================================================

You: Hello! What's the weather like?

Claude: I don't have access to real-time weather data, but I'd be happy 
to help you find weather information! Could you let me know your location?

You: exit
Goodbye!
```

## How It Works

The application:

1. **Checks for API key**: Ensures your `ANTHROPIC_API_KEY` is set
2. **Initializes the client**: Creates an Anthropic API client
3. **Maintains conversation history**: Keeps track of all messages in the conversation
4. **Streams responses**: Shows Claude's response in real-time as it's generated
5. **Loops until exit**: Continues the conversation until you type 'quit' or 'exit'

## Code Overview

### Key Components

- **Environment variable check**: Validates that the API key is present
- **Anthropic client**: Initializes the connection to Claude API
- **Conversation history**: List that stores all user and assistant messages
- **Streaming**: Uses `client.messages.stream()` to get real-time responses
- **Error handling**: Catches and displays errors without crashing

### API Parameters

- `model`: "claude-sonnet-4-20250514" (Claude Sonnet 4)
- `max_tokens`: 1024 (limits response length)
- `messages`: Conversation history in the format Claude expects

## Customization

### Change the Model

Edit the `model` parameter in `claude_terminal_chat.py`:

```python
model="claude-haiku-4-5-20251001"  # Faster, more economical
# or
model="claude-opus-4-1-20250514"   # Most capable
```

### Adjust Response Length

Change the `max_tokens` parameter:

```python
max_tokens=2048  # Longer responses
```

### Add System Prompts

Add a system parameter to customize Claude's behavior:

```python
with client.messages.stream(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    system="You are a helpful coding assistant. Keep responses concise.",
    messages=conversation_history
) as stream:
```

## Troubleshooting

### "ANTHROPIC_API_KEY environment variable not set"

Make sure you've exported your API key. Run:

```bash
echo $ANTHROPIC_API_KEY
```

If it's empty, set it again.

### "pip: command not found"

Install pip or use `pip3` instead of `pip`.

### Module not found errors

Make sure you installed the requirements:

```bash
pip install --break-system-packages anthropic
```

## Next Steps

Once you're comfortable with this basic example, you can:

- Add a system prompt for specialized behavior
- Save conversation history to a file
- Add support for tool use and web search
- Create a more sophisticated UI with colors and formatting
- Implement conversation branching or saving/loading sessions

## Resources

- [Anthropic API Documentation](https://docs.anthropic.com/)
- [Claude API Python SDK](https://github.com/anthropics/anthropic-sdk-python)
- [Prompt Engineering Guide](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
