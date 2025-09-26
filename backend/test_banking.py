#!/usr/bin/env python3
"""
Test script for banking login automation
This script demonstrates the step-by-step login process
"""

from play import banking_login_automation

def test_banking_login():
    """Test the banking login automation with a sample URL"""
    
    print("🏦 Banking Login Automation Test")
    print("=" * 50)
    
    # You can replace this with any banking application URL
    test_urls = [
        "https://demo.bank.com",
        "https://test-bank.example.com",
        "https://your-banking-app.com"
    ]
    
    print("Available test URLs:")
    for i, url in enumerate(test_urls, 1):
        print(f"  {i}. {url}")
    
    print("\nOr enter your own banking application URL:")
    custom_url = input("Enter URL (or press Enter to skip): ").strip()
    
    if custom_url:
        bank_url = custom_url
    else:
        bank_url = test_urls[0]  # Use first test URL
    
    print(f"\n🚀 Testing with URL: {bank_url}")
    print("📋 Default credentials: admin / admin123")
    print("=" * 50)
    
    # Run the automation
    result = banking_login_automation(bank_url, "admin", "admin123")
    
    # Display results
    print("\n" + "=" * 50)
    print("📊 TEST RESULTS:")
    print("=" * 50)
    
    if result["success"]:
        print("✅ Test completed successfully!")
        print(f"📍 Final URL: {result['final_url']}")
        print(f"🔗 Total URLs visited: {len(result['urls_visited'])}")
        print("\n📋 URL Journey:")
        for i, url in enumerate(result['urls_visited'], 1):
            print(f"   {i}. {url}")
        print(f"\n🎯 Login successful: {result['login_successful']}")
    else:
        print("❌ Test failed!")
        print(f"🚨 Error: {result['error']}")
        if 'urls' in result:
            print(f"🔗 URLs visited: {len(result['urls'])}")
            for i, url in enumerate(result['urls'], 1):
                print(f"   {i}. {url}")
    
    print("\n📸 Screenshots taken:")
    print("   - banking_login_page.png (login form)")
    print("   - banking_after_login.png (final page)")
    print("   - banking_debug_*.png (debug screenshots)")
    print("   - banking_error.png (if error occurred)")

if __name__ == "__main__":
    test_banking_login()
