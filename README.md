# Classical Cryptography Simulator

A Flask web app for demonstrating classical and modern cryptography workflows in the browser, including RSA, AES, DES, Diffie-Hellman, CMAC, MD5, and more.

## Local Run

1. Install Python 3.10+.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start the app:

```bash
python app.py
```

4. Open `http://localhost:5000`

The app reads the `PORT` environment variable automatically, so it also works on hosted platforms.

## Deploy As A Website

This project is ready to deploy on common Python hosts.

### Render

1. Push this folder to GitHub.
2. In Render, create a new `Web Service`.
3. Connect the repository.
4. Render will detect `render.yaml`, or you can use:
   Build command: `pip install -r requirements.txt`
   Start command: `gunicorn --bind 0.0.0.0:$PORT app:app`
5. Deploy.

Render-specific files already included:

- `render.yaml`
- `runtime.txt`
- `.gitignore`

### Railway / Heroku-style platforms

This repo includes a `Procfile` with:

```txt
web: gunicorn --bind 0.0.0.0:$PORT app:app
```

That is enough for platforms that look for a Procfile.

## Main Files

- `app.py`: Flask routes and API endpoints
- `templates/`: HTML pages
- `static/`: JavaScript and CSS
- `requirements.txt`: Python dependencies
- `render.yaml`: Render deployment config

## Notes

- Visit `/` for the home page and `/rsa` for the RSA simulator page.
- The older root-level HTML files are not needed for deployment; Flask serves the versions inside `templates/`.
