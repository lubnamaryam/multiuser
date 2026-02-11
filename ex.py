def max(a,b,c):

    if a>b and a>c:
        return a
    elif b>a and b>c:
        return b
    else:
        return c
a=int(input("Enter number:"))    
b=int(input("Enter number:"))
c=int(input("Enter number:"))
print("max number is:",max(a,b,c))