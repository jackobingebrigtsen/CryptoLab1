"""
Cryptography Operations Module
Implements classical cipher algorithms: Shift, Playfair, and Hill ciphers
"""

from .math_utils import (
    char_to_num, num_to_char, determinant, gcd,
    char_matrix_to_numeric, validate_matrix_invertible,
    multiply_vector_matrix, matrix_inverse_mod
)
from math import gcd as math_gcd

MOD = 26

# ==================== SHIFT CIPHER ====================
def validate_shift_key(key):
    """Validate shift cipher key (0 <= k <= 26)"""
    try:
        k = int(key)
        if k < 0 or k > 26:
            return False, "Key must be between 0 and 26"
        return True, None
    except:
        return False, "Key must be a valid integer"

def encrypt_shift(text, key):
    """Encrypt text using Shift cipher"""
    text = text.upper()
    result = ""
    for c in text:
        if c.isalpha():
            result += chr((ord(c) - 65 + key) % 26 + 65)
        else:
            result += c
    return result

def decrypt_shift(text, key):
    """Decrypt text using Shift cipher"""
    text = text.upper()
    result = ""
    for c in text:
        if c.isalpha():
            result += chr((ord(c) - 65 - key + 26) % 26 + 65)
        else:
            result += c
    return result

# ==================== PLAYFAIR CIPHER ====================
def generate_playfair_matrix(key):
    """Generate 5x5 Playfair key matrix"""
    key = key.upper().replace('J', 'I').replace(' ', '')
    key = ''.join(c for c in key if c.isalpha())
    
    used = set()
    letters = []
    for ch in key + 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
        if ch not in used:
            used.add(ch)
            letters.append(ch)
    
    matrix = [letters[i*5:(i+1)*5] for i in range(5)]
    return matrix

def find_pos_playfair(matrix, ch):
    """Find position of character in Playfair matrix"""
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == ch:
                return (i, j)
    return None

def create_digraphs(text):
    """Split text into digraphs (pairs of characters)"""
    text = text.upper().replace('J', 'I').replace(' ', '')
    text = ''.join(c for c in text if c.isalpha())
    
    pairs = []
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i + 1] if i + 1 < len(text) else None
        
        if b is None:
            pairs.append(a + 'X')
            i += 1
        elif a == b:
            pairs.append(a + 'X')
            i += 1
        else:
            pairs.append(a + b)
            i += 2
    return pairs

def encrypt_playfair(text, key):
    """Encrypt text using Playfair cipher"""
    matrix = generate_playfair_matrix(key)
    pairs = create_digraphs(text)
    cipher = ""
    steps = []
    
    for pair in pairs:
        a, b = pair[0], pair[1]
        r1, c1 = find_pos_playfair(matrix, a)
        r2, c2 = find_pos_playfair(matrix, b)
        
        step_msg = f"Encrypting pair {a}{b} -> "
        
        if r1 == r2:
            cipher += matrix[r1][(c1 + 1) % 5]
            cipher += matrix[r2][(c2 + 1) % 5]
            step_msg += matrix[r1][(c1 + 1) % 5] + matrix[r2][(c2 + 1) % 5]
        elif c1 == c2:
            cipher += matrix[(r1 + 1) % 5][c1]
            cipher += matrix[(r2 + 1) % 5][c2]
            step_msg += matrix[(r1 + 1) % 5][c1] + matrix[(r2 + 1) % 5][c2]
        else:
            cipher += matrix[r1][c2]
            cipher += matrix[r2][c1]
            step_msg += matrix[r1][c2] + matrix[r2][c1]
        
        steps.append(step_msg)
    
    return {
        'cipher': cipher,
        'matrix': matrix,
        'pairs': pairs,
        'steps': steps
    }

def decrypt_playfair(text, key):
    """Decrypt text using Playfair cipher"""
    matrix = generate_playfair_matrix(key)
    text = text.upper().replace('J', 'I').replace(' ', '')
    text = ''.join(c for c in text if c.isalpha())
    
    if len(text) % 2 != 0:
        text += 'X'
    
    plain = ""
    steps = []
    
    for i in range(0, len(text), 2):
        a = text[i]
        b = text[i + 1]
        r1, c1 = find_pos_playfair(matrix, a)
        r2, c2 = find_pos_playfair(matrix, b)
        
        step_msg = f"Decrypting pair {a}{b} -> "
        
        if r1 == r2:
            plain += matrix[r1][(c1 - 1) % 5]
            plain += matrix[r2][(c2 - 1) % 5]
            step_msg += matrix[r1][(c1 - 1) % 5] + matrix[r2][(c2 - 1) % 5]
        elif c1 == c2:
            plain += matrix[(r1 - 1) % 5][c1]
            plain += matrix[(r2 - 1) % 5][c2]
            step_msg += matrix[(r1 - 1) % 5][c1] + matrix[(r2 - 1) % 5][c2]
        else:
            plain += matrix[r1][c2]
            plain += matrix[r2][c1]
            step_msg += matrix[r1][c2] + matrix[r2][c1]
        
        steps.append(step_msg)
    
    if plain.endswith('X'):
        plain = plain[:-1]
    
    return {
        'plain': plain,
        'matrix': matrix,
        'steps': steps
    }

# ==================== HILL CIPHER ====================
def encrypt_hill(text, key_matrix):
    """Encrypt text using Hill cipher"""
    steps = []
    
    # Validate plaintext
    original_text = text
    text = text.upper().replace(' ', '')
    text = ''.join(c for c in text if c.isalpha())
    
    if not text:
        return None, ["Error: Plaintext must contain at least one alphabetic character"]
    
    # Validate matrix independently
    is_valid, error_msg = validate_matrix_invertible(key_matrix, MOD)
    if not is_valid:
        return None, [error_msg]
    
    n = len(key_matrix)
    
    # Check block compatibility
    if len(text) % n != 0:
        padding_needed = n - (len(text) % n)
        text += 'X' * padding_needed
        steps.append(f"Plaintext length {len(original_text)} is not divisible by {n}")
        steps.append(f"Padding with {padding_needed} X's -> {text}")
    
    steps.append("")
    steps.append("Key Matrix:")
    steps.extend([' '.join(map(str, r)) for r in key_matrix])
    steps.append("")
    
    result = ""
    for i in range(0, len(text), n):
        block = [char_to_num(c) for c in text[i:i+n]]
        steps.append(f"Block: {text[i:i+n]} -> Vector: {' '.join(map(str, block))}")
        cipher = multiply_vector_matrix(block, key_matrix)
        steps.append(f"Encrypted Vector: {' '.join(map(str, cipher))} -> {' '.join(num_to_char(v) for v in cipher)}")
        result += ''.join(num_to_char(v) for v in cipher)
    
    steps.append("")
    steps.append(f"Final Cipher Text: {result}")
    return result, steps

def decrypt_hill(text, key_matrix):
    """Decrypt text using Hill cipher"""
    steps = []
    
    # Validate ciphertext
    original_text = text
    text = text.upper().replace(' ', '')
    text = ''.join(c for c in text if c.isalpha())
    
    if not text:
        return None, ["Error: Ciphertext must contain at least one alphabetic character"]
    
    # Validate matrix independently
    is_valid, error_msg = validate_matrix_invertible(key_matrix, MOD)
    if not is_valid:
        return None, [error_msg]
    
    # Find inverse matrix
    inv_key, inv_error = matrix_inverse_mod(key_matrix, MOD)
    if inv_error:
        return None, [inv_error]
    
    steps.append("Finding Inverse Matrix...")
    steps.extend([' '.join(map(str, r)) for r in inv_key])
    steps.append("")
    
    n = len(key_matrix)
    result = ""
    for i in range(0, len(text), n):
        block = [char_to_num(c) for c in text[i:i+n]]
        steps.append(f"Cipher Block: {text[i:i+n]} -> Vector: {' '.join(map(str, block))}")
        plain = multiply_vector_matrix(block, inv_key)
        steps.append(f"Decrypted Vector: {' '.join(map(str, plain))} -> {' '.join(num_to_char(v) for v in plain)}")
        result += ''.join(num_to_char(v) for v in plain)
    
    steps.append("")
    steps.append(f"Final Plain Text: {result}")
    return result, steps
