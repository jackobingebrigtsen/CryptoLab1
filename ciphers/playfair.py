# Playfair Cipher Implementation

ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"  # I/J combined

def generate_matrix(key):
    """Generate 5x5 key matrix"""
    key = key.upper().replace('J', 'I').replace(' ', '')
    # Remove non-alpha chars
    key = ''.join(c for c in key if c.isalpha())
    
    seen = set()
    matrix = []
    
    # Add key chars first
    for ch in key + ALPHABET:
        if ch not in seen and ch in ALPHABET:
            seen.add(ch)
            matrix.append(ch)
    
    return matrix

def find_pos(matrix, ch):
    """Find position of character in matrix"""
    idx = matrix.index(ch)
    return {'row': idx // 5, 'col': idx % 5}

def get_char_at(matrix, row, col):
    """Get character at position"""
    return matrix[row * 5 + col]

def preprocess_text(text):
    """Convert text to digraphs"""
    text = text.upper().replace('J', 'I').replace(' ', '')
    # Remove non-alpha chars
    text = ''.join(c for c in text if c.isalpha())
    
    digraphs = []
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i + 1] if i + 1 < len(text) else 'X'
        
        if a == b:
            digraphs.append(a + 'X')
            i += 1
        else:
            digraphs.append(a + b)
            i += 2
    
    # Ensure even number of characters
    if digraphs and len(digraphs[-1]) == 1:
        digraphs[-1] += 'X'
    
    return digraphs

def encrypt_pair(a, b, matrix):
    """Encrypt a digraph"""
    p1 = find_pos(matrix, a)
    p2 = find_pos(matrix, b)
    
    if p1['row'] == p2['row']:
        # Same row - shift right
        c1 = get_char_at(matrix, p1['row'], (p1['col'] + 1) % 5)
        c2 = get_char_at(matrix, p2['row'], (p2['col'] + 1) % 5)
    elif p1['col'] == p2['col']:
        # Same column - shift down
        c1 = get_char_at(matrix, (p1['row'] + 1) % 5, p1['col'])
        c2 = get_char_at(matrix, (p2['row'] + 1) % 5, p2['col'])
    else:
        # Rectangle - swap columns
        c1 = get_char_at(matrix, p1['row'], p2['col'])
        c2 = get_char_at(matrix, p2['row'], p1['col'])
    
    return c1 + c2

def decrypt_pair(a, b, matrix):
    """Decrypt a digraph"""
    p1 = find_pos(matrix, a)
    p2 = find_pos(matrix, b)
    
    if p1['row'] == p2['row']:
        # Same row - shift left
        c1 = get_char_at(matrix, p1['row'], (p1['col'] - 1) % 5)
        c2 = get_char_at(matrix, p2['row'], (p2['col'] - 1) % 5)
    elif p1['col'] == p2['col']:
        # Same column - shift up
        c1 = get_char_at(matrix, (p1['row'] - 1) % 5, p1['col'])
        c2 = get_char_at(matrix, (p2['row'] - 1) % 5, p2['col'])
    else:
        # Rectangle - swap columns
        c1 = get_char_at(matrix, p1['row'], p2['col'])
        c2 = get_char_at(matrix, p2['row'], p1['col'])
    
    return c1 + c2

def process(plaintext, key):
    """Process Playfair cipher"""
    matrix = generate_matrix(key)
    digraphs = preprocess_text(plaintext)
    
    # ========== ENCRYPTION ==========
    ciphertext = ""
    enc_steps = []
    
    for digraph in digraphs:
        encrypted = encrypt_pair(digraph[0], digraph[1], matrix)
        ciphertext += encrypted
        enc_steps.append({
            'plaintext': digraph,
            'ciphertext': encrypted
        })
    
    # ========== DECRYPTION ==========
    final_text = ""
    dec_steps = []
    
    for i in range(0, len(ciphertext), 2):
        decrypted = decrypt_pair(ciphertext[i], ciphertext[i + 1], matrix)
        final_text += decrypted
        dec_steps.append({
            'ciphertext': ciphertext[i:i+2],
            'plaintext': decrypted
        })
    
    # Format matrix for display (5x5)
    matrix_display = []
    for i in range(5):
        row = []
        for j in range(5):
            ch = matrix[i * 5 + j]
            row.append('I/J' if ch == 'I' else ch)
        matrix_display.append(row)
    
    return {
        'matrix': matrix_display,
        'digraphs': digraphs,
        'ciphertext': ciphertext,
        'final_text': final_text,
        'encryption_steps': enc_steps,
        'decryption_steps': dec_steps
    }
