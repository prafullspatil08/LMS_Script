import requests
import urllib.parse

# === CONFIGURATION ===
CANVAS_BASE_URL = "https://your-canvas-domain.instructure.com"
CLIENT_ID = "YOUR_CLIENT_ID"
CLIENT_SECRET = "YOUR_CLIENT_SECRET"
REDIRECT_URI = "YOUR_REGISTERED_REDIRECT_URI"  # e.g. http://localhost:8080/oauth2response

# === STEP 1: Direct user to authorize ===
auth_url = (
    f"{CANVAS_BASE_URL}/login/oauth2/auth"
    f"?client_id={CLIENT_ID}"
    f"&response_type=code"
    f"&redirect_uri={urllib.parse.quote(REDIRECT_URI)}"
)

print("1. Open this URL in your browser and authorize the app:")
print(auth_url)
print("\n2. After authorizing, you will be redirected to your redirect URI with a code parameter.")
code = input("3. Paste the 'code' value from the URL here: ").strip()

# === STEP 2: Exchange code for access token ===
token_url = f"{CANVAS_BASE_URL}/login/oauth2/token"
data = {
    "grant_type": "authorization_code",
    "client_id": CLIENT_ID,
    "client_secret": CLIENT_SECRET,
    "redirect_uri": REDIRECT_URI,
    "code": code
}

response = requests.post(token_url, data=data)
if response.status_code == 200:
    token_info = response.json()
    print("\n=== ACCESS TOKEN ===")
    print(token_info["access_token"])
    print("\nAdd this value to your canvas_config.json as the api_token.")
    if "refresh_token" in token_info:
        print("\n=== REFRESH TOKEN ===")
        print(token_info["refresh_token"])
        print("Store this if you want to refresh your access token automatically.")
else:
    print("Failed to get access token!")
    print("Status:", response.status_code)
    print("Response:", response.text)