# If age is 18 or above, the person can vote. Otherwise, they cannot.
age=int(input("how old are you?"))
if age >= 18:
    print("You can vote. go ahead")
else:
    print("You cannot vote yet. ask your parents for help.")