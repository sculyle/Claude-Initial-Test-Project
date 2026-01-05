#!/usr/bin/env python3
"""
Claude Terminal Chat with Web Search
Demonstrates how to use Claude API with tool use (web search capability)
"""

import os
import sys
from anthropic import Anthropic

def main():
    """Main function demonstrating Claude with web search tool"""
    
    # Check if API key is set
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("ERROR: ANTHROPIC_API_KEY environment variable not set")
        print("\nTo set it, run:")
        print("  export ANTHROPIC_API_KEY='your-api-key-here'")
        sys.exit(1)
    
    # Initialize the Anthropic client
    client = Anthropic(api_key=api_key)
    
    print("=" * 60)
    print("Claude Terminal Chat with Web Search")
    print("=" * 60)
    print("This example shows Claude using web search to answer questions")
    print("Try asking about recent events or current information!")
    print("=" * 60)
    print()
    
    conversation_history = []
    
    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nGoodbye!")
            break
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        if not user_input:
            continue
        
        # Add user message to history
        conversation_history.append({
            "role": "user",
            "content": user_input
        })
        
        try:
            print("\nClaude: ", end="", flush=True)
            
            # Stream the response with web search tool enabled
            with client.messages.stream(
                model="claude-sonnet-4-20250514",
                max_tokens=2048,
                messages=conversation_history,
                # Enable web search tool
                tools=[
                    {
                        "type": "web_search_20250305",
                        "name": "web_search"
                    }
                ]
            ) as stream:
                assistant_response = ""
                
                # Process the stream
                for event in stream:
                    # Handle different event types
                    if hasattr(event, 'type'):
                        if event.type == 'content_block_start':
                            if hasattr(event, 'content_block') and hasattr(event.content_block, 'type'):
                                if event.content_block.type == 'tool_use':
                                    print(f"\n[Using tool: {event.content_block.name}]", flush=True)
                        
                        elif event.type == 'content_block_delta':
                            if hasattr(event, 'delta') and hasattr(event.delta, 'type'):
                                if event.delta.type == 'text_delta':
                                    text = event.delta.text
                                    print(text, end="", flush=True)
                                    assistant_response += text
                
                # Get the final message from the stream
                final_message = stream.get_final_message()
                
                # Extract all content including tool use results
                full_content = []
                for block in final_message.content:
                    if block.type == 'text':
                        full_content.append({
                            "type": "text",
                            "text": block.text
                        })
                    elif block.type == 'tool_use':
                        full_content.append({
                            "type": "tool_use",
                            "id": block.id,
                            "name": block.name,
                            "input": block.input
                        })
            
            print("\n")
            
            # Add assistant response to history with full content
            conversation_history.append({
                "role": "assistant",
                "content": full_content if full_content else assistant_response
            })
            
        except Exception as e:
            print(f"\n\nError: {e}")
            print("Please try again.\n")
            conversation_history.pop()


if __name__ == "__main__":
    main()
