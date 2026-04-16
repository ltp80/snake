def fibonacci(n: int):
    """
    take step and put into the world known fibonacci sequence
    """
    a, b = 0, 1
    for i in range(n):
        a, b = b, a+b
    
    return b

print(fibonacci(3))

# 0+1 
#1+1
#1+2
#2+3
#5+3
#8+5
#