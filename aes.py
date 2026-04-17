# ================= AES CONSTANTS =================

SBOX = [
 99,124,119,123,242,107,111,197,48,1,103,43,254,215,171,118,
202,130,201,125,250,89,71,240,173,212,162,175,156,164,114,192,
183,253,147,38,54,63,247,204,52,165,229,241,113,216,49,21,
4,199,35,195,24,150,5,154,7,18,128,226,235,39,178,117,
9,131,44,26,27,110,90,160,82,59,214,179,41,227,47,132,
83,209,0,237,32,252,177,91,106,203,190,57,74,76,88,207,
208,239,170,251,67,77,51,133,69,249,2,127,80,60,159,168,
81,163,64,143,146,157,56,245,188,182,218,33,16,255,243,210,
205,12,19,236,95,151,68,23,196,167,126,61,100,93,25,115,
96,129,79,220,34,42,144,136,70,238,184,20,222,94,11,219,
224,50,58,10,73,6,36,92,194,211,172,98,145,149,228,121,
231,200,55,109,141,213,78,169,108,86,244,234,101,122,174,8,
186,120,37,46,28,166,180,198,232,221,116,31,75,189,139,138,
112,62,181,102,72,3,246,14,97,53,87,185,134,193,29,158,
225,248,152,17,105,217,142,148,155,30,135,233,206,85,40,223,
140,161,137,13,191,230,66,104,65,153,45,15,176,84,187,22
]

INV_SBOX = [
 82,9,106,213,48,54,165,56,191,64,163,158,129,243,215,251,
124,227,57,130,155,47,255,135,52,142,67,68,196,222,233,203,
84,123,148,50,166,194,35,61,238,76,149,11,66,250,195,78,
8,46,161,102,40,217,36,178,118,91,162,73,109,139,209,37,
114,248,246,100,134,104,152,22,212,164,92,204,93,101,182,146,
108,112,72,80,253,237,185,218,94,21,70,87,167,141,157,132,
144,216,171,0,140,188,211,10,247,228,88,5,184,179,69,6,
208,44,30,143,202,63,15,2,193,175,189,3,1,19,138,107,
58,145,17,65,79,103,220,234,151,242,207,206,240,180,230,115,
150,172,116,34,231,173,53,133,226,249,55,232,28,117,223,110,
71,241,26,113,29,41,197,137,111,183,98,14,170,24,190,27,
252,86,62,75,198,210,121,32,154,219,192,254,120,205,90,244,
31,221,168,51,136,7,199,49,177,18,16,89,39,128,236,95,
96,81,127,169,25,181,74,13,45,229,122,159,147,201,156,239,
160,224,59,77,174,42,245,176,200,235,187,60,131,83,153,97,
23,43,4,126,186,119,214,38,225,105,20,99,85,33,12,125
]

RCON = [1,2,4,8,16,32,64,128,27,54]

# ================= HELPER FUNCTIONS =================

def xtime(a):
    return ((a << 1) ^ 0x1B) & 0xFF if a & 0x80 else (a << 1)

def mul(a, b):
    r = 0
    for _ in range(8):
        if b & 1:
            r ^= a
        a = xtime(a)
        b >>= 1
    return r & 0xFF

def print_state(state, title):
    print(title)
    for r in range(4):
        for c in range(4):
            print(f"{state[r][c]:3}", end=" ")
        print()
    print()

# ================= AES TRANSFORMS =================

def sub_bytes(s): return [[SBOX[b] for b in row] for row in s]
def inv_sub_bytes(s): return [[INV_SBOX[b] for b in row] for row in s]

def shift_rows(s):
    return [s[0], s[1][1:]+s[1][:1], s[2][2:]+s[2][:2], s[3][3:]+s[3][:3]]

def inv_shift_rows(s):
    return [s[0], s[1][-1:]+s[1][:-1], s[2][-2:]+s[2][:-2], s[3][-3:]+s[3][:-3]]

def mix_columns(s):
    for i in range(4):
        c = [s[r][i] for r in range(4)]
        t = c[0]^c[1]^c[2]^c[3]
        s[0][i] ^= t ^ xtime(c[0]^c[1])
        s[1][i] ^= t ^ xtime(c[1]^c[2])
        s[2][i] ^= t ^ xtime(c[2]^c[3])
        s[3][i] ^= t ^ xtime(c[3]^c[0])
    return s

def inv_mix_columns(s):
    for i in range(4):
        c = [s[r][i] for r in range(4)]
        s[0][i] = mul(c[0],14)^mul(c[1],11)^mul(c[2],13)^mul(c[3],9)
        s[1][i] = mul(c[0],9)^mul(c[1],14)^mul(c[2],11)^mul(c[3],13)
        s[2][i] = mul(c[0],13)^mul(c[1],9)^mul(c[2],14)^mul(c[3],11)
        s[3][i] = mul(c[0],11)^mul(c[1],13)^mul(c[2],9)^mul(c[3],14)
    return s

def add_round_key(s, k):
    return [[s[r][c]^k[r][c] for c in range(4)] for r in range(4)]

# ================= KEY EXPANSION =================

def key_expansion(key_bytes):
    if len(key_bytes) != 16:
        raise ValueError("Key must be exactly 16 bytes")

    kb = key_bytes[:]
    w = [kb[i:i+4] for i in range(0,16,4)]

    for i in range(4,44):
        t = w[i-1][:]
        if i % 4 == 0:
            t = t[1:]+t[:1]
            t = [SBOX[b] for b in t]
            t[0] ^= RCON[i//4-1]
        w.append([w[i-4][j]^t[j] for j in range(4)])

    return [[w[r+i] for i in range(4)] for r in range(0,44,4)]

# ================= AES ENCRYPT =================

def aes_encrypt(pt, key_bytes, verbose=True):
    if len(pt) != 16:
        raise ValueError("Plaintext must be exactly 16 bytes")

    s = [[ord(pt[r+4*c]) for c in range(4)] for r in range(4)]
    rk = key_expansion(key_bytes)

    if verbose: print_state(s, "Initial State")

    s = add_round_key(s, rk[0])
    if verbose: print_state(s, "After AddRoundKey (0)")

    for r in range(1,10):
        s = sub_bytes(s)
        s = shift_rows(s)
        s = mix_columns(s)
        s = add_round_key(s, rk[r])
        if verbose: print_state(s, f"After Round {r}")

    s = sub_bytes(s)
    s = shift_rows(s)
    s = add_round_key(s, rk[10])
    if verbose: print_state(s, "Final Ciphertext State")

    return s

# ================= AES DECRYPT =================

def aes_decrypt(c, key_bytes, verbose=True):
    rk = key_expansion(key_bytes)
    s = add_round_key(c, rk[10])

    for r in range(9,0,-1):
        s = inv_shift_rows(s)
        s = inv_sub_bytes(s)
        s = add_round_key(s, rk[r])
        s = inv_mix_columns(s)
        if verbose: print_state(s, f"After InvRound {r}")

    s = inv_shift_rows(s)
    s = inv_sub_bytes(s)
    s = add_round_key(s, rk[0])
    if verbose: print_state(s, "Recovered Plaintext State")

    return s

# ================= TERMINAL =================

if __name__ == '__main__':
    pt = input("Enter plaintext (16 chars): ")
    key_bytes = input("Enter key (32 hex chars): ").strip()

    cipher = aes_encrypt(pt, key_bytes, verbose=True)

    print("Ciphertext (decimal):")
    print([cipher[r][c] for c in range(4) for r in range(4)])

    plain = aes_decrypt(cipher, key_bytes, verbose=True)

    print("Decrypted plaintext:")
    print("".join(chr(plain[r][c]) for c in range(4) for r in range(4)))
