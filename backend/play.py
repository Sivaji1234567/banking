from playwright.sync_api import sync_playwright
import time

def banking_login_automation(bank_url, username="aaaaa", password="aaaaaaaaaaa"):
    """
    Simple banking login automation - just captures URL after login
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            print(f"🌐 Navigating to: {bank_url}")
            page.goto(bank_url, timeout=300000)
            time.sleep(3)
            print(f"📍 Initial URL: {page.url}")

            # Check for browser compatibility warning and click Continue
            print("🔍 Checking for browser compatibility warning...")
            continue_selectors = [
                "button:has-text('Continue')",
                "input[value='Continue']",
                "a:has-text('Continue')",
                "button:has-text('Proceed')",
                "input[value='Proceed']"
            ]
            
            for selector in continue_selectors:
                try:
                    if page.is_visible(selector):
                        print(f"✅ Found continue button: {selector}")
                        page.click(selector, timeout=50000)
                        time.sleep(3)
                        print(f"📍 After continue click: {page.url}")
                        break
                except:
                    continue

            # Step 1: Find and click login button
            print("🔍 Looking for login button...")
            login_selectors = [
                "a:has-text('Login')",
                "a:has-text('Sign In')",
                "a:has-text('Sign in')",
                "button:has-text('Login')",
                "button:has-text('Sign In')",
                "button:has-text('Sign in')",
                "a[href*='login']",
                "button[class*='login']",
                "a[class*='login']"
            ]
            
            login_clicked = False
            for selector in login_selectors:
                try:
                    if page.is_visible(selector):
                        print(f"✅ Found login button: {selector}")
                        page.click(selector, timeout=50000)
                        login_clicked = True
                        break
                except:
                    continue
            
            if not login_clicked:
                print("⚠️ No login button found, checking if already on login page...")
                current_url = page.url.lower()
                if any(keyword in current_url for keyword in ['login', 'signin', 'auth', 'signin.aspx']):
                    print("✅ Already on login page, proceeding with form filling...")
                else:
                    return {"success": False, "error": "No login button found"}
            
            # Wait for login page
            time.sleep(3)
            print(f"📍 After login click: {page.url}")

            # Step 2: Fill username
            print("🔍 Looking for username field...")
            username_selectors = [
                "input[name='username']",
                "input[name='email']",
                "input[name='user']",
                "input[type='email']",
                "input[type='text'][placeholder*='username']",
                "input[type='text'][placeholder*='email']"
            ]
            
            username_filled = False
            for selector in username_selectors:
                try:
                    if page.is_visible(selector):
                        print(f"✅ Found username field: {selector}")
                        page.fill(selector, username)
                        username_filled = True
                        break
                except:
                    continue
            
            if not username_filled:
                return {"success": False, "error": "Username field not found"}

            # Step 3: Fill password
            print("🔍 Looking for password field...")
            password_selectors = [
                "input[name='password']",
                "input[name='pass']",
                "input[type='password']",
                "input[placeholder*='password']"
            ]
            
            password_filled = False
            for selector in password_selectors:
                try:
                    if page.is_visible(selector):
                        print(f"✅ Found password field: {selector}")
                        page.fill(selector, password)
                        password_filled = True
                        break
                except:
                    continue
            
            if not password_filled:
                return {"success": False, "error": "Password field not found"}

            # Step 4: Click submit button
            print("🔍 Looking for submit button...")
            submit_selectors = [
                "button[type='submit']",
                "input[type='submit']",
                "button:has-text('Login')",
                "button:has-text('Sign In')",
                "button:has-text('Submit')",
                "form button"
            ]
            
            submit_clicked = False
            for selector in submit_selectors:
                try:
                    if page.is_visible(selector):
                        print(f"✅ Found submit button: {selector}")
                        page.click(selector, timeout=5000)
                        submit_clicked = True
                        break
                except:
                    continue
            
            if not submit_clicked:
                return {"success": False, "error": "Submit button not found"}

            # Wait for login to complete and capture final URL
            print("⏳ Waiting for login to complete...")
            time.sleep(5)
            
            final_url = page.url
            print(f"📍 Final URL after login: {final_url}")
            
            return {
                "success": True,
                "final_url": final_url,
                "initial_url": bank_url
            }

        except Exception as e:
            print(f"❌ Error: {str(e)}")
            return {"success": False, "error": str(e)}

        finally:
            browser.close()

if __name__ == "__main__":
    # Get URL and credentials
    bank_url = input("Enter the banking application URL: ").strip()
    
    if not bank_url:
        print("❌ No URL provided")
        exit()
    
    username = input("Enter username (or press Enter for default 'admin'): ").strip() or "admin"
    password = input("Enter password (or press Enter for default 'admin123'): ").strip() or "admin123"
    
    print(f"\n🚀 Starting banking login automation...")
    print(f"📍 URL: {bank_url}")
    print(f"👤 Username: {username}")
    print(f"🔐 Password: {'*' * len(password)}")
    print("-" * 50)
    
    result = banking_login_automation(bank_url, username, password)
    
    print("\n" + "=" * 50)
    print("📊 RESULTS:")
    print("=" * 50)
    
    if result["success"]:
        print("✅ Login automation completed!")
        print(f"📍 Final URL: {result['final_url']}")
        print(f"🔗 Initial URL: {result['initial_url']}")
    else:
        print("❌ Login automation failed!")
        print(f"🚨 Error: {result['error']}")

