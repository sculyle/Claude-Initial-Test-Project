#!/usr/bin/env python3
"""
Enhanced Terminal Chat with Claude
A feature-rich CLI tool with colors, conversation saving, and more
"""

import os
import sys
import json
from datetime import datetime
from anthropic import Anthropic

# ANSI color codes for terminal output
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'


def print_header():
    """Print the application header"""
    print(Colors.CYAN + "=" * 60 + Colors.ENDC)
    print(Colors.BOLD + Colors.GREEN + "Claude Terminal Chat - Enhanced Version" + Colors.ENDC)
    print(Colors.CYAN + "=" * 60 + Colors.ENDC)
    print("Commands:")
    print(f"  {Colors.YELLOW}quit/exit{Colors.ENDC} - End conversation")
    print(f"  {Colors.YELLOW}save{Colors.ENDC} - Save conversation to file")
    print(f"  {Colors.YELLOW}clear{Colors.ENDC} - Clear conversation history")
    print(f"  {Colors.YELLOW}count{Colors.ENDC} - Show message count")
    print(Colors.CYAN + "=" * 60 + Colors.ENDC)
    print()


def save_conversation(history, filename=None):
    """Save conversation history to a JSON file"""
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"conversation_{timestamp}.json"
    
    try:
        with open(filename, 'w') as f:
            json.dump({
                'timestamp': datetime.now().isoformat(),
                'messages': history
            }, f, indent=2)
        print(f"\n{Colors.GREEN}Conversation saved to: {filename}{Colors.ENDC}\n")
    except Exception as e:
        print(f"\n{Colors.RED}Error saving conversation: {e}{Colors.ENDC}\n")


def main():
    """Main function to run the enhanced terminal chat"""
    
    # Check if API key is set
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print(f"{Colors.RED}ERROR: ANTHROPIC_API_KEY environment variable not set{Colors.ENDC}")
        print("\nTo set it, run:")
        print(f"  {Colors.YELLOW}export ANTHROPIC_API_KEY='your-api-key-here'{Colors.ENDC}")
        print("\nGet your API key from: https://console.anthropic.com/")
        sys.exit(1)
    
    # Initialize the Anthropic client
    client = Anthropic(api_key=api_key)
    
    print_header()
    
    # Conversation history
    conversation_history = []
    
    while True:
        # Get user input
        try:
            user_input = input(f"{Colors.BOLD}{Colors.BLUE}You:{Colors.ENDC} ").strip()
        except (KeyboardInterrupt, EOFError):
            print(f"\n\n{Colors.GREEN}Goodbye!{Colors.ENDC}")
            break
        
        # Handle commands
        if user_input.lower() in ['quit', 'exit', 'q']:
            print(f"{Colors.GREEN}Goodbye!{Colors.ENDC}")
            break
        
        if user_input.lower() == 'save':
            if conversation_history:
                save_conversation(conversation_history)
            else:
                print(f"\n{Colors.YELLOW}No conversation to save yet.{Colors.ENDC}\n")
            continue
        
        if user_input.lower() == 'clear':
            conversation_history = []
            print(f"\n{Colors.GREEN}Conversation history cleared.{Colors.ENDC}\n")
            continue
        
        if user_input.lower() == 'count':
            user_msgs = sum(1 for msg in conversation_history if msg['role'] == 'user')
            assistant_msgs = sum(1 for msg in conversation_history if msg['role'] == 'assistant')
            print(f"\n{Colors.CYAN}Messages - You: {user_msgs}, Claude: {assistant_msgs}{Colors.ENDC}\n")
            continue
        
        # Skip empty inputs
        if not user_input:
            continue
        
        # Add user message to history
        conversation_history.append({
            "role": "user",
            "content": user_input
        })
        
        try:
            # Call Claude API
            print(f"\n{Colors.BOLD}{Colors.GREEN}Claude:{Colors.ENDC} ", end="", flush=True)
            
            # Stream the response
            with client.messages.stream(
                model="claude-sonnet-4-20250514",
                max_tokens=2048,
                messages=conversation_history
            ) as stream:
                assistant_response = ""
                for text in stream.text_stream:
                    print(text, end="", flush=True)
                    assistant_response += text
            
            print("\n")  # New line after response
            
            # Add assistant response to history
            conversation_history.append({
                "role": "assistant",
                "content": assistant_response
            })
            
        except Exception as e:
            print(f"\n\n{Colors.RED}Error: {e}{Colors.ENDC}")
            print("Please try again.\n")
            # Remove the last user message if there was an error
            conversation_history.pop()


if __name__ == "__main__":
    main()
