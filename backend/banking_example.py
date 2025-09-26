#!/usr/bin/env python3
"""
Banking Login Automation Example
Usage examples for the banking_login_automation function
"""

from play import banking_login_automation

def example_usage():
    """Example usage of the banking login automation"""
    
    # Example 1: Basic usage with default credentials
    print("Example 1: Basic usage")
    result = banking_login_automation("https://your-bank-url.com")
    print(f"Result: {result}")
    
    # Example 2: Custom credentials
    print("\nExample 2: Custom credentials")
    result = banking_login_automation(
        "https://your-bank-url.com", 
        username="testuser", 
        password="testpass123"
    )
    print(f"Result: {result}")
    
    # Example 3: Multiple banks (if you have multiple URLs)
    banks = [
        {"url": "https://bank1.com", "username": "admin", "password": "admin123"},
        {"url": "https://bank2.com", "username": "user", "password": "pass123"},
    ]
    
    print("\nExample 3: Multiple banks")
    for bank in banks:
        print(f"\nTesting: {bank['url']}")
        result = banking_login_automation(
            bank["url"], 
            bank["username"], 
            bank["password"]
        )
        print(f"Result: {result}")

if __name__ == "__main__":
    example_usage()
