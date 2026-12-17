# User Profile Card Generator

A beginner-friendly project using HTML, CSS, JavaScript and Python Flask.

## Features

- Form fields for name, bio and profile image URL.
- Sends form data to Flask using a JSON POST request.
- Flask validates required fields, bio length and HTTPS image URLs.
- Invalid input returns HTTP 400 with a clear error message.
- Profile card is created from the JSON response returned by Flask.
- User-provided text is displayed with `textContent`, not inserted as HTML.

## Requirements

- Python 3.9 or newer
- pip

## Setup and run

1. Open this project folder in VS Code.
2. Open the terminal in VS Code.
3. Create a virtual environment (recommended):

   ```bash
   python -m venv venv
   ```

4. Activate it on Windows:

   ```bash
   venv\\Scripts\\activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Start the Flask server:

   ```bash
   python app.py
   ```

7. Open this address in your browser:

   http://127.0.0.1:5000

## Test valid input

- Name: Sanjay
- Bio: B.Tech CSE student interested in web development.
- Image URL: Use a direct image URL beginning with `https://`.

Click **Generate profile**. The card should appear on the page.

## Test invalid input

Try each case:
- Leave the name empty.
- Leave the bio empty.
- Enter a bio longer than 300 characters.
- Enter an image URL beginning with `http://` instead of `https://`.

The server should respond with HTTP 400 and an error message.

## Project structure

```text
user_profile_card_generator/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

## API

### POST `/profile`

Request JSON:

```json
{
  "name": "Sanjay",
  "bio": "B.Tech CSE student",
  "imageUrl": "https://example.com/profile.jpg"
}
```

Success response: HTTP 200 with the validated profile JSON.

Error response: HTTP 400 with an `error` message.
