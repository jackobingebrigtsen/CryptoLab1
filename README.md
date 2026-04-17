# Classical Cryptography Simulator - Flask Version

A Python Flask web application for simulating classical encryption ciphers with step-by-step visualization.

## Features

- **Vigenère Cipher**: Polyalphabetic substitution cipher using a repeating key
- **Playfair Cipher**: Digraph substitution cipher using a 5×5 key matrix
- **Affine Cipher**: Mathematical cipher using modular arithmetic
- **Extended Euclidean Algorithm**: Helper for computing modular inverses

## Installation

1. **Install Python** (3.7+)

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Project Structure

```
├── app.py                      # Flask main application
├── requirements.txt            # Python dependencies
├── ciphers/                    # Cipher implementations
│   ├── __init__.py
│   ├── vigenere.py
│   ├── playfair.py
│   ├── affine.py
│   └── euclidean.py
├── templates/                  # HTML templates
│   ├── index.html
│   ├── vigenere.html
│   ├── playfair.html
│   ├── affine.html
│   └── euclidean.html
└── static/                     # CSS and JavaScript
    ├── style.css
    ├── vigenere.js
    ├── playfair.js
    ├── affine.js
    └── euclidean.js
```

## API Endpoints

### Vigenère Cipher
- **POST** `/api/vigenere`
- Body: `{ "plaintext": "message", "key": "key" }`

### Playfair Cipher
- **POST** `/api/playfair`
- Body: `{ "plaintext": "message", "key": "key" }`

### Affine Cipher
- **POST** `/api/affine`
- Body: `{ "plaintext": "message", "alpha": 5, "beta": 8 }`

### Extended Euclidean Algorithm
- **POST** `/api/euclidean`
- Body: `{ "a": 26, "b": 5 }`

## About

This is an educational tool for learning classical cryptography. It visualizes the encryption and decryption process step-by-step to help students understand how these algorithms work.

---

**Designed for Cryptography Lab Demonstration & Learning**
