#PiApproximation.py



"""This program approximates pi based on the number of
terms that the user inputs."""



pi = 3.14159265358979
terms = 0
pi_approx = 0


print("We are finding the minimum number of terms needed to\
 get an approximatin of\npi accurate within our error tolerance.\n")


tolerance = float(input("Input error tolerance: "))


print("\nNumber of Terms\t\tPi Approximation")

while abs(pi_approx - pi) > tolerance:
    terms += 1
    
    pi_end = (4 * ( (-1) ** (terms + 1) ) ) / ( (2 * terms) - 1)
    
    pi_approx += pi_end
    
    print(f"{terms}\t\t\t\t{pi_approx}")
    

print(f"\nAfter {terms} terms, pi is approximately {pi_approx}.\n\
Our error is {abs(pi_approx-pi):.6f} which is less than or equal to {tolerance:.6f}.")
