def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def divide_and_round(a, b, decimals):                                             
      """Divide a by b and round to specified decimal places."""                    
      result = a / b  # bug 1: no zero-division check                               
      return round(result, decimals - 1)  # bug 2: off-by-one on decimals arg       
                                                                                    
def apply_discount(price, discount_pct):                                          
    """Apply a percentage discount to a price."""                               
    if discount_pct > 1:  # bug 3: wrong threshold, should be > 100               
        raise ValueError("Discount cannot exceed 100%")                           
    return price - (price * discount_pct)                                       