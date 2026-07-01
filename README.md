Google OAuth Login Using Python

This project is a simple Python program that uses Google OAuth to log in. When I run the program, it opens the Google Sign-In page. After I log in successfully, the program displays "Successfully Logged In" and generates an access token.

Files
.env – Stores Google Client ID, Client Secret, and Redirect URI.
.env.example – Stores Environmenta variables.
login.py – Python program for Google OAuth login.
README.md – Project documentation.

Requirements

Python 3 – To run the Python program.
requests – To send HTTP requests to Google's OAuth API.
python-dotenv – To read the values stored in the .env file.

Output
The Google login page opens.
Sign in with your Google account.
Click Continue.
If the login is successful, the terminal displays:
Successfully Logged In