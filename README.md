# Quick Note Application

A simple note-taking web application built using Python Flask, SQLite, HTML, CSS and JavaScript.

## Features

- Create and save notes.
- View all saved notes.
- Display newest notes first.
- Store notes permanently using SQLite.
- Reject empty notes on the server.
- Update the notes list without refreshing the page.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## Installation

1. Clone or download this repository.

2. Open the project folder in VS Code.

3. Create a virtual environment:

   python -m venv venv

4. Activate the environment on Windows:

   venv\Scripts\activate

5. Install Flask:

   pip install flask

## Run the Application

Run this command:

python app.py

Open your browser and visit:

http://127.0.0.1:5000

The SQLite database and notes table are created automatically when the application starts.

## Project Structure

notes_app/
    app.py
    templates/
        index.html
    README.md

## Database

SQLite stores the notes in notes.db.

Each note contains:
- id
- text
- created_at

## Author

Al Thahira Tasneem