import os
import webbrowser
import requests
from dotenv import load_dotenv
from urllib.parse import urlencode, urlparse, parse_qs
from http.server import HTTPServer, BaseHTTPRequestHandler

# Load environment variables
load_dotenv()

CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
REDIRECT_URI = os.getenv("REDIRECT_URI")

AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
SCOPES = "openid email profile"

authorization_code = None


class OAuthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        global authorization_code

        query = parse_qs(urlparse(self.path).query)
        authorization_code = query.get("code", [None])[0]

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        self.wfile.write(b"""
        <html>
        <body>
        <h2>Login Successful!</h2>
        <p>You can close this window.</p>
        </body>
        </html>
        """)


def google_login():
    try:
        params = {
            "client_id": CLIENT_ID,
            "redirect_uri": REDIRECT_URI,
            "response_type": "code",
            "scope": SCOPES,
            "access_type": "offline",
            "prompt": "consent"
        }

        login_url = AUTH_URL + "?" + urlencode(params)

        print("Opening Google Login...")
        webbrowser.open(login_url)

        server = HTTPServer(("localhost", 8080), OAuthHandler)
        server.handle_request()

        if authorization_code is None:
            print("Login Failed")
            return

        token_data = {
            "code": authorization_code,
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "redirect_uri": REDIRECT_URI,
            "grant_type": "authorization_code"
        }

        response = requests.post(TOKEN_URL, data=token_data)

        if response.status_code == 200:
            print("Successfully Logged In")
            print("Access Token:")
            print(response.json()["access_token"])
        else:
            print("Login Failed")
            print(response.text)

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    google_login()