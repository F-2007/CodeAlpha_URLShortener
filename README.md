# CodeAlpha URL Shortener

A simple and elegant URL shortener web application built with Python, Flask, and SQLite.

## Features
- Convert long URLs into 6-character short links.
- Automatically redirects users to the original URL when they visit the short link.
- Friendly error handling for invalid or expired short links.
- Uses SQLite for lightweight, file-based storage.
- Auto-creates the database (`urls.db`) on the first run.

## Prerequisites
- Python 3.7 or higher

## Installation

1. Clone this repository or download the source code.
2. Navigate to the project directory:
   ```bash
   cd CodeAlpha_URLShortener
   ```
3. (Optional but recommended) Create and activate a virtual environment:
   - **Windows:**
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   - **macOS/Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
4. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run

1. Make sure you are in the project directory and your virtual environment is activated (if you created one).
2. Start the Flask server:
   ```bash
   python app.py
   ```
3. Open your web browser and go to:
   `http://127.0.0.1:5000/`

## How the Project Works
- **`app.py`**: The main Flask backend. It initializes the SQLite database (`urls.db`) on the first run, handles routing for the home page (`/`) to process form submissions, and handles dynamic routes (`/<short_code>`) to redirect users to their original URLs.
- **`templates/index.html`**: The frontend UI. It uses Jinja2 templating to dynamically display flash messages, errors, and the generated short URL.
- **SQLite Database**: Stores the mappings between the generated alphanumeric 6-character short code and the original long URL.
