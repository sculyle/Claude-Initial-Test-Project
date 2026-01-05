#!/usr/bin/env python3
"""
Simple Terminal Chat with Claude
A basic CLI tool to interact with Claude API from your terminal
"""

import os
import sys
from anthropic import Anthropic

def main():
    """Main function to run the terminal chat"""
    
    # Check if API key is set
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("ERROR: ANTHROPIC_API_KEY environment variable not set")
        print("\nTo set it, run:")
        print("  export ANTHROPIC_API_KEY='your-api-key-here'")
        print("\nGet your API key from: https://console.anthropic.com/")
        sys.exit(1)
    
    # Initialize the Anthropic client
    client = Anthropic(api_key=api_key)
    
    print("=" * 60)
    print("Claude Terminal Chat")
    print("=" * 60)
    print("Type your messages and press Enter to send.")
    print("Type 'quit' or 'exit' to end the conversation.")
    print("=" * 60)
    print()
    
    # Conversation history
    conversation_history = []
    
    while True:
        # Get user input
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nGoodbye!")
            break
        
        # Check for exit commands
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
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
            print("\nClaude: ", end="", flush=True)
            
            # Stream the response
            with client.messages.stream(
                model="claude-sonnet-4-20250514",
                max_tokens=1024,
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
            print(f"\n\nError: {e}")
            print("Please try again.\n")
            # Remove the last user message if there was an error
            conversation_history.pop()


if __name__ == "__main__":
    main()
