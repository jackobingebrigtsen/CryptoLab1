# Affine Cipher Implementation

from . import euclidean

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def char_to_num(c):
    return ALPHABET.index(c)

def num_to_char(n):
    return ALPHABET[n % 26]

def gcd(a, b):
    """Compute GCD"""
    while b:
        a, b = b, a % b
    return a

def process(plaintext, alpha, beta):
    """Process Affine cipher"""
    plaintext = plaintext.upper().replace(' ', '')
    
    # ========== VALIDATE ALPHA ==========
    ee_result = euclidean.extended_euclidean(26, alpha)
    
    if ee_result['gcd'] != 1:
        return {
            'error': f'α has no modular inverse (gcd(26, {alpha}) = {ee_result["gcd"]})'
        }
    
    # Calculate alpha inverse
    alpha_inv = (ee_result['y'] % 26 + 26) % 26
    
    # ========== ENCRYPTION ==========
    ciphertext = ""
    enc_steps = []
    
    for ch in plaintext:
        P = char_to_num(ch)
        C = (alpha * P + beta) % 26
        ciphertext += num_to_char(C)
        enc_steps.append({
            'plaintext': ch,
            'p_val': P,
            'alpha': alpha,
            'beta': beta,
            'c_val': C,
            'ciphertext': num_to_char(C)
        })
    
    # ========== DECRYPTION ==========
    final_text = ""
    dec_steps = []
    
    for ch in ciphertext:
        C = char_to_num(ch)
        P = (alpha_inv * (C - beta + 26)) % 26
        final_text += num_to_char(P)
        dec_steps.append({
            'ciphertext': ch,
            'c_val': C,
            'alpha_inv': alpha_inv,
            'beta': beta,
            'p_val': P,
            'plaintext': num_to_char(P)
        })
    
    return {
        'alpha': alpha,
        'beta': beta,
        'alpha_inv': alpha_inv,
        'plaintext': plaintext,
        'ciphertext': ciphertext,
        'final_text': final_text,
        'encryption_steps': enc_steps,
        'decryption_steps': dec_steps,
        'euclidean': {
            'steps': ee_result['steps'],
            'explanations': ee_result['explanations'],
            'gcd': ee_result['gcd']
        }
    }
