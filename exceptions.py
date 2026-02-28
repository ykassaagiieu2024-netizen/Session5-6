name = input("Enter your name: ")
print("hello", name)

age = input("Enter your age: ")
try:
    print("you were born in", 2025-int(age))
except ValueError:
    print("I am sorry", name, "but that is not a real number") # Adds an exception so it does not crash when writing something

# Value error catches typing errors in functions

else:
    print("Thank you for playing fair")

# Else acts when none of the exceptions happen

finally:
    print("End of Game") # Always happens no matter what

# Exceptions help to protect us from errors