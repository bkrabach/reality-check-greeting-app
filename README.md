# Greeting App

A small Flask app demonstrating user interaction:
load a form, type a name, submit, see a personalized greeting.

## Routes

- `GET /` serves a form with a `name` text input and a "Greet me" submit button.
- `POST /greet` accepts the form submission and renders a greeting page containing `Hello, {name}!` in an `<h1>`.

## Run

```
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000/ in your browser.

## Why this exists

This is a fixture for end-to-end testing the
[Amplifier reality-check capability](https://github.com/microsoft/amplifier-bundle-reality-check)
against a target that requires real browser interaction (form fill + submit + response check).
