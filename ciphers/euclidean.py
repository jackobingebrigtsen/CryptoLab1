# Extended Euclidean Algorithm

def extended_euclidean(a, b):
    """
    Compute gcd(a,b) and x,y such that ax + by = gcd(a,b)
    """
    steps = []
    explanations = []
    
    r_prev, r = a, b
    x_prev, x = 1, 0
    y_prev, y = 0, 1
    
    i = 1
    
    while r != 0:
        q = r_prev // r
        
        r_next = r_prev - q * r
        x_next = x_prev - q * x
        y_next = y_prev - q * y
        
        # Store table row
        steps.append({
            'i': i,
            'q': q,
            'r': r,
            'x': x,
            'y': y
        })
        
        # Store explanations
        explanations.append(f"{r_prev} = {q} × {r} + {r_next}")
        explanations.append(f"x{i} = {x_prev} − {q} × {x} = {x_next}")
        explanations.append(f"y{i} = {y_prev} − {q} × {y} = {y_next}")
        
        r_prev = r
        r = r_next
        x_prev = x
        x = x_next
        y_prev = y
        y = y_next
        
        i += 1
    
    return {
        'gcd': r_prev,
        'x': x_prev,
        'y': y_prev,
        'steps': steps,
        'explanations': explanations
    }

def compute(a, b):
    """Compute extended Euclidean algorithm"""
    result = extended_euclidean(a, b)
    return result
