#!/usr/bin/env python3
"""
Test script to verify Claude API setup
"""

import os
import sys

def test_api_key():
    """Test if API key is set"""
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("❌ ANTHROPIC_API_KEY not set")
        print("\nTo set it, run:")
        print("  export ANTHROPIC_API_KEY='your-api-key-here'")
        return False
    print("✓ ANTHROPIC_API_KEY is set")
    return True


def test_import():
    """Test if anthropic library is installed"""
    try:
        import anthropic
        print("✓ anthropic library is installed")
        print(f"  Version: {anthropic.__version__}")
        return True
    except ImportError:
        print("❌ anthropic library not installed")
        print("\nTo install, run:")
        print("  pip install anthropic")
        return False


def test_api_connection():
    """Test API connection with a simple call"""
    try:
        from anthropic import Anthropic
        
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        client = Anthropic(api_key=api_key)
        
        print("✓ Testing API connection...", end=" ", flush=True)
        
        # Make a simple API call
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=50,
            messages=[
                {"role": "user", "content": "Say 'hello' in one word."}
            ]
        )
        
        response = message.content[0].text
        print(f"Success!")
        print(f"  Claude responded: {response}")
        return True
        
    except Exception as e:
        print(f"Failed!")
        print(f"  Error: {e}")
        return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("Claude API Setup Test")
    print("=" * 60)
    print()
    
    tests_passed = 0
    tests_total = 3
    
    # Test 1: API Key
    if test_api_key():
        tests_passed += 1
    print()
    
    # Test 2: Library Import
    if test_import():
        tests_passed += 1
    print()
    
    # Test 3: API Connection (only if previous tests passed)
    if tests_passed == 2:
        if test_api_connection():
            tests_passed += 1
    print()
    
    # Summary
    print("=" * 60)
    if tests_passed == tests_total:
        print("✓ All tests passed! You're ready to use Claude in your terminal.")
        print("\nTry running:")
        print("  python3 claude_terminal_chat.py")
    else:
        print(f"❌ {tests_total - tests_passed} test(s) failed. Please fix the issues above.")
        sys.exit(1)
    print("=" * 60)


if __name__ == "__main__":
    main()
