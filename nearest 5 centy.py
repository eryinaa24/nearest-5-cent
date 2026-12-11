#pseudocode
# START
# Read A
# Calculate nearest 5 cent=round(A*20)/20
# Display nearest 5 cent
# END

A=float(input())

#nearest 5 cent = C
def C(A):
    return round(A*20)/20

print(f"{C(A):.2f}")
