# Vigenere Cipher Implementation

ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

def char_to_num(c):
    return ALPHABET.index(c)

def num_to_char(n):
    return ALPHABET[n % 26]

def generate_key(text, key):
    """Repeat key to match text length"""
    result = ""
    for i in range(len(text)):
        result += key[i % len(key)]
    return result

def process(plaintext, key):
    """Process Vigenere cipher encryption and decryption"""
    plaintext = plaintext.upper().replace(' ', '')
    key = key.upper().replace(' ', '')
    
    if not plaintext or not key:
        return {'error': 'Invalid input'}
    
    # Generate full key
    full_key = generate_key(plaintext, key)
    
    # ========== ENCRYPTION ==========
    ciphertext = ""
    enc_steps = []
    
    for i, p_char in enumerate(plaintext):
        p = char_to_num(p_char)
        k = char_to_num(full_key[i])
        c = (p + k) % 26
        ciphertext += num_to_char(c)
        enc_steps.append({
            'plaintext': p_char,
            'key': full_key[i],
            'p_val': p,
            'k_val': k,
            'c_val': c,
            'ciphertext': num_to_char(c)
        })
    
    # ========== DECRYPTION ==========
    final_text = ""
    dec_steps = []
    
    dec_key = generate_key(ciphertext, key)
    
    for i, c_char in enumerate(ciphertext):
        c = char_to_num(c_char)
        k = char_to_num(dec_key[i])
        p = (c - k + 26) % 26
        final_text += num_to_char(p)
        dec_steps.append({
            'ciphertext': c_char,
            'key': dec_key[i],
            'c_val': c,
            'k_val': k,
            'p_val': p,
            'plaintext': num_to_char(p)
        })
    
    return {
        'plaintext': plaintext,
        'key': key,
        'ciphertext': ciphertext,
        'final_text': final_text,
        'encryption_steps': enc_steps,
        'decryption_steps': dec_steps,
        'plaintext_chars': list(plaintext),
        'key_chars': list(full_key),
        'ciphertext_chars': list(ciphertext)
    }
