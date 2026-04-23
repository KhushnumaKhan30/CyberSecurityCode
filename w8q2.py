# Check Group, Ring, Field in SageMath

n = int(input("Enter a number (mod n): "))

# Create Zn (integers modulo n)
Zn = Integers(n)

print("Set:", Zn)

# Check if it is a field
if Zn.is_field():
    print("It is a FIELD")

# Check if it is a ring
elif Zn.is_ring():
    print("It is a RING but not a field")

# Check if it is a group (under addition)
elif Zn.is_group():
    print("It is a GROUP")

else:
    print("None of these")