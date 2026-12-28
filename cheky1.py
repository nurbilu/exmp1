def sign(n):
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"
    return "zero is neither positive nor negative"

print(sign(1))
print(sign(-3))
print(sign(0))