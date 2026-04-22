import os

from flask import Flask, render_template, request, jsonify
from ciphers import vigenere, playfair, affine, euclidean, rsa, cmac, diffie_hellman, md5
import aes_des as ad
import fermat

app = Flask(__name__)

# ================= ROUTES =================

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/vigenere')
def vigenere_page():
    return render_template('vigenere.html')

@app.route('/playfair')
def playfair_page():
    return render_template('playfair.html')

@app.route('/affine')
def affine_page():
    return render_template('affine.html')

@app.route('/euclidean')
def euclidean_page():
    return render_template('euclidean.html')

@app.route('/aes')
def aes_page():
    return render_template('aes.html')

@app.route('/des')
def des_page():
    return render_template('des.html')

@app.route('/fermat')
def fermat_page():
    return render_template('fermat.html')

@app.route('/rsa')
def rsa_page():
    return render_template('rsa.html')

@app.route('/diffie-hellman')
def diffie_hellman_page():
    return render_template('diffie_hellman.html')

@app.route('/md5')
def md5_page():
    return render_template('md5.html')

@app.route('/cmac')
def cmac_page():
    return render_template('cmac.html')

# ================= APIs =================

@app.route('/api/vigenere', methods=['POST'])
def api_vigenere():
    data = request.json
    pt = data.get('plaintext', '').upper().replace(' ', '')
    key = data.get('key', '').upper().replace(' ', '')
    if not pt or not key:
        return jsonify({'error': 'Enter plaintext and key'}), 400
    return jsonify(vigenere.process(pt, key))


@app.route('/api/playfair', methods=['POST'])
def api_playfair():
    data = request.json
    pt = data.get('plaintext', '').upper()
    key = data.get('key', '').upper()
    if not pt or not key:
        return jsonify({'error': 'Enter plaintext and key'}), 400
    return jsonify(playfair.process(pt, key))


@app.route('/api/affine', methods=['POST'])
def api_affine():
    data = request.json
    pt = data.get('plaintext', '').upper().replace(' ', '')
    a = int(data.get('alpha'))
    b = int(data.get('beta'))
    return jsonify(affine.process(pt, a, b))


@app.route('/api/euclidean', methods=['POST'])
def api_euclidean():
    data = request.json
    a = int(data.get('a'))
    b = int(data.get('b'))
    return jsonify(euclidean.compute(a, b))


@app.route('/api/aes', methods=['POST'])
def api_aes():
    data = request.json
    mode = data.get('mode')
    key = data.get('key')

    key_hex = key.encode().hex() if len(key) == 16 else key

    if mode == 'encrypt':
        pt = data.get('plaintext')
        cipher_hex, steps = ad.encrypt_aes(pt, key_hex, 'hex', 'ECB')
        return jsonify({'cipher': list(bytes.fromhex(cipher_hex)), 'steps': "\n".join(steps)})

    if mode == 'decrypt':
        cipher = bytes(data.get('cipher')).hex()
        pt, steps = ad.decrypt_aes(cipher, key_hex, 'hex', 'ECB')
        return jsonify({'plaintext': pt, 'steps': "\n".join(steps)})


@app.route('/api/des', methods=['POST'])
def api_des():
    data = request.json
    mode = data.get('mode')
    key = data.get('key')

    key_hex = key.encode().hex() if len(key) == 8 else key

    if mode == 'encrypt':
        pt = data.get('plaintext')
        cipher_hex, steps = ad.encrypt_des(pt, key_hex, 'hex', 'ECB')
        return jsonify({'cipher': list(bytes.fromhex(cipher_hex)), 'steps': "\n".join(steps)})

    if mode == 'decrypt':
        cipher = bytes(data.get('cipher')).hex()
        pt, steps = ad.decrypt_des(cipher, key_hex, 'hex', 'ECB')
        return jsonify({'plaintext': pt, 'steps': "\n".join(steps)})


@app.route('/api/fermat', methods=['POST'])
def api_fermat():
    data = request.json
    a = int(data.get('a'))
    p = int(data.get('p'))

    if not fermat.is_prime(p):
        return jsonify({'error': 'p must be prime'}), 400

    result, steps = fermat.mod_pow_with_steps(a, p-1, p)
    return jsonify({'result': result, 'steps': steps})


@app.route('/api/rsa', methods=['POST'])
def api_rsa():
    data = request.json or {}
    try:
        return jsonify(rsa.process(
            data.get('p'),
            data.get('q'),
            data.get('e'),
            data.get('message')
        ))
    except ValueError as err:
        return jsonify({'error': str(err)}), 400


@app.route('/api/diffie-hellman', methods=['POST'])
def api_diffie_hellman():
    data = request.json or {}
    try:
        return jsonify(diffie_hellman.process(
            data.get('q'),
            data.get('alpha'),
            data.get('xa'),
            data.get('xb')
        ))
    except ValueError as err:
        return jsonify({'error': str(err)}), 400


@app.route('/api/md5', methods=['POST'])
def api_md5():
    data = request.json or {}
    try:
        return jsonify(md5.process(data.get('message', '')))
    except ValueError as err:
        return jsonify({'error': str(err)}), 400


@app.route('/api/cmac', methods=['POST'])
def api_cmac():
    data = request.json or {}
    try:
        return jsonify(cmac.compute_cmac(
            data.get('message', ''),
            data.get('key', '')
        ))
    except ValueError as err:
        return jsonify({'error': str(err)}), 400


@app.route('/api/cmac/verify', methods=['POST'])
def api_cmac_verify():
    data = request.json or {}
    try:
        return jsonify(cmac.verify_cmac(
            data.get('message', ''),
            data.get('key', ''),
            data.get('tag', '')
        ))
    except ValueError as err:
        return jsonify({'error': str(err)}), 400


# ================= RUN =================
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', '').lower() in {'1', 'true', 'yes'}
    app.run(host='0.0.0.0', port=port, debug=debug)
