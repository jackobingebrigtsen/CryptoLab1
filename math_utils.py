"""
Mathematical Utilities Module
Provides reusable functions for matrix operations, number theory, and basic cryptographic math
"""

from math import gcd as math_gcd
from functools import reduce
import math

# ==================== CHARACTER CONVERSION ====================
def char_to_num(c):
    """Convert single character to numeric value (A=0, B=1, ..., Z=25)"""
    return ord(c.upper()) - 65

def num_to_char(n):
    """Convert numeric value to character (0=A, 1=B, ..., 25=Z)"""
    return chr((n % 26 + 26) % 26 + 65)

# ==================== MATRIX OPERATIONS ====================
def matrix_add(a, b, mod=None):
    """Add two matrices element-wise (optionally modulo a number)"""
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        raise ValueError("Matrices must be same dimensions for addition")
    
    result = []
    for i in range(len(a)):
        row = []
        for j in range(len(a[0])):
            val = a[i][j] + b[i][j]
            if mod:
                val = val % mod
            row.append(val)
        result.append(row)
    return result

def matrix_subtract(a, b, mod=None):
    """Subtract matrix b from matrix a (optionally modulo a number)"""
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        raise ValueError("Matrices must be same dimensions for subtraction")
    
    result = []
    for i in range(len(a)):
        row = []
        for j in range(len(a[0])):
            val = a[i][j] - b[i][j]
            if mod:
                val = (val % mod + mod) % mod
            row.append(val)
        result.append(row)
    return result

def matrix_multiply(a, b, mod=None):
    """Multiply two matrices (optionally modulo a number)"""
    rows_a = len(a)
    cols_a = len(a[0]) if a else 0
    rows_b = len(b)
    cols_b = len(b[0]) if b else 0
    
    if cols_a != rows_b:
        raise ValueError(f"Cannot multiply {rows_a}x{cols_a} matrix with {rows_b}x{cols_b} matrix")
    
    result = [[0] * cols_b for _ in range(rows_a)]
    for i in range(rows_a):
        for j in range(cols_b):
            for k in range(cols_a):
                result[i][j] += a[i][k] * b[k][j]
            if mod:
                result[i][j] = result[i][j] % mod
    
    return result

def multiply_vector_matrix(vector, matrix, mod=26):
    """Multiply a vector by a matrix (modulo)"""
    n = len(matrix)
    result = [0] * n
    
    for j in range(n):
        for i in range(n):
            result[j] += vector[i] * matrix[i][j]
        result[j] = result[j] % mod
    
    return result

def transpose(matrix):
    """Transpose a matrix"""
    return [[matrix[i][j] for i in range(len(matrix))] for j in range(len(matrix[0]))]

# ==================== DETERMINANT ====================
def determinant(matrix):
    """Calculate determinant of a square matrix"""
    n = len(matrix)
    
    if n == 1:
        return matrix[0][0]
    
    if n == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    
    det = 0
    for j in range(n):
        minor = [row[:j] + row[j+1:] for row in matrix[1:]]
        cofactor = ((-1) ** j) * matrix[0][j] * determinant(minor)
        det += cofactor
    
    return det

def matrix_inverse_mod(matrix, mod=26):
    """Find modular inverse of a matrix (mod 26)"""
    n = len(matrix)
    
    # Calculate determinant
    det = determinant(matrix)
    det_mod = (det % mod + mod) % mod
    
    # Check if invertible
    if math_gcd(det_mod, mod) != 1:
        return None, f"Matrix not invertible. gcd(det, {mod}) != 1"
    
    # Find modular inverse of determinant
    det_inv = mod_inverse(det_mod, mod)
    
    if n == 1:
        return [[det_inv]], None
    
    if n == 2:
        # For 2x2: inv(A) = (1/det) * [[d, -b], [-c, a]]
        inv_matrix = [
            [(det_inv * matrix[1][1]) % mod, (-det_inv * matrix[0][1]) % mod],
            [(-det_inv * matrix[1][0]) % mod, (det_inv * matrix[0][0]) % mod]
        ]
        return inv_matrix, None
    
    # For larger matrices, use adjugate matrix method
    adj = adjugate(matrix)
    inv_matrix = [[(det_inv * adj[i][j]) % mod for j in range(n)] for i in range(n)]
    return inv_matrix, None

def adjugate(matrix):
    """Calculate adjugate (adjoint) matrix"""
    n = len(matrix)
    if n == 1:
        return [[1]]
    
    adj = [[0] * n for _ in range(n)]
    
    for i in range(n):
        for j in range(n):
            minor = [row[:j] + row[j+1:] for k, row in enumerate(matrix) if k != i]
            cofactor = ((-1) ** (i + j)) * determinant(minor)
            adj[j][i] = cofactor
    
    return adj

# ==================== NUMBER THEORY ====================
def gcd(a, b):
    """Find greatest common divisor"""
    while b != 0:
        a, b = b, a % b
    return a

def extended_gcd(a, b):
    """Extended Euclidean Algorithm - returns (gcd, x, y) where gcd = ax + by"""
    if b == 0:
        return a, 1, 0
    else:
        gcd_val, x1, y1 = extended_gcd(b, a % b)
        x = y1
        y = x1 - (a // b) * y1
        return gcd_val, x, y

def mod_inverse(a, m):
    """Find modular inverse: (a * inv) % m == 1"""
    gcd_val, x, _ = extended_gcd(a, m)
    if gcd_val != 1:
        raise ValueError(f"Modular inverse does not exist for a={a}, m={m}; gcd={gcd_val}")
    return (x % m + m) % m

def extended_gcd_steps(a, b):
    """Extended Euclidean Algorithm with step-by-step output"""
    steps = []
    original_a, original_b = a, b
    
    steps.append(f"Finding modular inverse using Extended Euclidean Algorithm")
    steps.append(f"Input: a={original_a}, m={original_b}")
    steps.append("")
    
    # Forward phase
    equations = []
    while b != 0:
        q = a // b
        r = a % b
        equations.append((a, b, q, r))
        steps.append(f"{a} = {b} × {q} + {r}")
        a, b = b, r
    
    steps.append(f"\ngcd({original_a}, {original_b}) = {a}")
    
    if a != 1:
        steps.append("Inverse does not exist!")
        return None, steps
    
    # Backward phase
    steps.append("\nBackward substitution:")
    x, y = 1, 0
    
    for i in range(len(equations) - 1, -1, -1):
        a_i, b_i, q_i, r_i = equations[i]
        steps.append(f"{r_i} = {a_i} - {b_i} × {q_i}")
        x, y = y, x - q_i * y
    
    steps.append(f"\nFinal result: x = {x}, y = {y}")
    steps.append(f"Modular inverse = {(x % original_b + original_b) % original_b}")
    
    return (x % original_b + original_b) % original_b, steps

def gcd_steps(a, b):
    """GCD calculation with step-by-step output"""
    steps = []
    while b != 0:
        steps.append(f"gcd({a}, {b})")
        a, b = b, a % b
    steps.append(f"gcd({a}, 0)")
    steps.append(f"GCD = {a}")
    return a, steps

# ==================== VALIDATION ====================
def char_matrix_to_numeric(char_matrix_str):
    """Convert character-based matrix to numeric matrix
    e.g., "CRYPTOGRA" -> 3x3 matrix with numeric values (A=0, B=1, ..., Z=25)"""
    char_matrix_str = char_matrix_str.upper().replace(' ', '')
    char_matrix_str = ''.join(c for c in char_matrix_str if c.isalpha())
    
    # Validate it's a perfect square
    matrix_size = int(math.sqrt(len(char_matrix_str)))
    if matrix_size * matrix_size != len(char_matrix_str):
        return None, f"Error: Matrix must be square (e.g., 3x3 or 2x2). You provided {len(char_matrix_str)} chars, which is not a perfect square."
    
    # Convert to numeric matrix
    matrix = []
    for i in range(matrix_size):
        row = []
        for j in range(matrix_size):
            char = char_matrix_str[i * matrix_size + j]
            row.append(char_to_num(char))
        matrix.append(row)
    
    return matrix, None

def validate_square_matrix(matrix):
    """Check if matrix is square"""
    n = len(matrix)
    for row in matrix:
        if len(row) != n:
            return False
    return True

def validate_matrix_invertible(matrix, mod=26):
    """Validate matrix is square and invertible modulo m"""
    n = len(matrix)
    
    # Check if square
    if not validate_square_matrix(matrix):
        return False, "Matrix must be square"
    
    # Calculate determinant
    det = determinant(matrix)
    det_mod = (det % mod + mod) % mod
    
    # Check if invertible
    if math_gcd(det_mod, mod) != 1:
        return False, f"Matrix not invertible. det={det}, gcd(det, {mod})={math_gcd(det_mod, mod)} ≠ 1"
    
    return True, None


# ==================== PRIMITIVE ROOTS ====================
def is_prime(n):
    """Simple primality check (sufficient for small lab inputs)"""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def factorize(n):
    """Return set of prime factors of n"""
    factors = set()
    # factor out 2s
    while n % 2 == 0:
        factors.add(2)
        n //= 2
    f = 3
    while f * f <= n:
        while n % f == 0:
            factors.add(f)
            n //= f
        f += 2
    if n > 1:
        factors.add(n)
    return factors


def primitive_roots(p):
    """Find all primitive roots modulo prime p.

    Returns (roots_list, steps) or (None, [error_message]) on failure.
    """
    steps = []
    if not isinstance(p, int) or p < 2:
        return None, ["Invalid modulus. Provide an integer >= 2"]

    # This implementation currently requires p to be prime.
    if not is_prime(p):
        return None, [f"{p} is not prime. Primitive roots search requires a prime modulus."]

    phi = p - 1
    steps.append(f"p = {p}, phi(p) = {phi}")

    factors = sorted(factorize(phi))
    steps.append(f"Prime factors of phi: {factors}")

    roots = []
    for g in range(2, p):
        is_root = True
        for q in factors:
            if pow(g, phi // q, p) == 1:
                is_root = False
                steps.append(f"g = {g} failed: g^{phi // q} ≡ 1 (mod {p})")
                break
        if is_root:
            roots.append(g)
            steps.append(f"g = {g} is a primitive root modulo {p}")

    if not roots:
        steps.append("No primitive roots found for the given modulus.")

    return roots, steps
