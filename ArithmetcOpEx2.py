#python program to evaluate (a+b)sq
a=float(input("Enter value of a: "))
b=float(input("Enter value of b: "))
print("\tWhole square of ({}+{}) : {} ".format(a,b,(a+b)**2))
print("------------OR-------------")
print("\tWhole square of ({}+{}) : {} ".format(a,b,((a**2)+(b**2)+(2*a*b))))
print("------------OR-------------")
print("\tWhole square of ({}+{}) : {} ".format(a,b,((a+b)*(a+b))))

