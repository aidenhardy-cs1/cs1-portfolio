#CramersRule.py


"""This program uses Cramer's Rule to find the solution of a system
of three linear equations in three variables."""



def det3(v1, v2, v3):
    determinant = v1[0] * (v2[1]*v3[2] - v3[1]*v2[2]) - v2[0] * (v1[1]*v3[2] - v3[1]*v1[2]) + v3[0] * (v1[1]*v2[2] - v2[1]*v1[2])
    return determinant


print("This program uses Cramer's Rule to solve a linear system.")
print("Enter each of 3 linear equations as four integers separated by space.")
print("For example, x - 2y + 3z = 4 should be entered as 1 -2 3 4.\n")

row00, row01, row02, b1 = input("Enter equation 1: ").split()
row10, row11, row12, b2 = input("Enter equation 2: ").split()
row20, row21, row22, b3 = input("Enter equation 3: ").split()


row00 = float(row00)
row01 = float(row01)
row02 = float(row02)
row10 = float(row10)
row11 = float(row11)
row12 = float(row12)
row20 = float(row20)
row21 = float(row21)
row22 = float(row22)
b1 = float(b1)
b2 = float(b2)
b3 = float(b3)


x = [row00, row10, row20]
y = [row01, row11, row21]
z = [row02, row12, row22]
b = [b1, b2, b3]


detA = det3(x, y, z)


if detA != 0:
    detX = det3(b, y, z)
    detY = det3(x, b, z)
    detZ = det3(x, y, b)
    
    print(f"The system has the unique solution ({detX/detA}, {detY/detA}, {detZ/detA})")

else:
    print("This system does not have a unique solution because the determinant is 0.")
    
    
