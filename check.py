def add_item(lst, x):
    lst.append(x)
    return lst
a = [1]
a.append(3)
b = a[:]
add_item(a, 2)
b.append(4)
print(a, b, a is b)
