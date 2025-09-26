# Banking Login Automation

A Python automation script using Playwright to automate banking application logins and capture URLs after successful authentication.

## Features

- 🔐 **Automated Login**: Handles username/password authentication
- 🌐 **Browser Compatibility**: Automatically handles browser compatibility warnings
- 📍 **URL Capture**: Captures the final URL after successful login
- 🎯 **Multi-Bank Support**: Works with various banking applications
- ⚡ **Fast & Reliable**: Optimized for speed and reliability

## Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r playwright_requirements.txt
   ```

2. **Install Playwright browsers:**
   ```bash
   playwright install chromium
   ```

## Usage

### Basic Usage
```bash
python play.py
```

### Programmatic Usage
```python
from play import banking_login_automation

result = banking_login_automation(
    bank_url="https://your-bank.com",
    username="your_username",
    password="your_password"
)

if result["success"]:
    print(f"Login successful! Final URL: {result['final_url']}")
else:
    print(f"Login failed: {result['error']}")
```

## Supported Banking Applications

- ✅ Texas Bay Credit Union
- ✅ General banking applications with standard login forms
- ✅ Applications with browser compatibility warnings

## File Structure

```
backend/
├── play.py                    # Main automation script
├── test_banking.py           # Test script
├── banking_example.py        # Usage examples
├── playwright_requirements.txt # Python dependencies
└── README.md                 # This file
```

## How It Works

1. **Navigate** to the banking application URL
2. **Handle** browser compatibility warnings (if any)
3. **Find** and click login/sign-in button
4. **Fill** username and password fields
5. **Submit** the login form
6. **Capture** the final URL after successful login

## Example Output

```
🌐 Navigating to: https://www.texasbaycu.org/
📍 Initial URL: https://www.texasbaycu.org/
🔍 Checking for browser compatibility warning...
✅ Found continue button: button:has-text('Continue')
📍 After continue click: https://texasbaycu.onlinebank.com/SignIn.aspx
🔍 Looking for login button...
✅ Already on login page, proceeding with form filling...
🔍 Looking for username field...
✅ Found username field: input[name='username']
🔍 Looking for password field...
✅ Found password field: input[name='password']
🔍 Looking for submit button...
✅ Found submit button: button[type='submit']
⏳ Waiting for login to complete...
📍 Final URL after login: https://texasbaycu.onlinebank.com/Dashboard.aspx

==================================================
📊 RESULTS:
==================================================
✅ Login automation completed!
📍 Final URL: https://texasbaycu.onlinebank.com/Dashboard.aspx
🔗 Initial URL: https://www.texasbaycu.org/
```

## Requirements

- Python 3.8+
- Playwright
- Chromium browser

## Security Note

⚠️ **Important**: This script is for educational and testing purposes only. Always ensure you have proper authorization before automating any banking applications.

## License

MIT License - Feel free to use and modify as needed.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

If you encounter any issues, please check the error messages and ensure all dependencies are properly installed.
