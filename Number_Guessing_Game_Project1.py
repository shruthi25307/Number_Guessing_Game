print("")
print("Welcome to the Number Guessing Game!")
print("Think of a number between 1-50, I will try guess it in at most 6 tries.")
print("Please answer only with 'y' or 'n'.")
s, e = 1, 50
for i in range(6):
    mid = (s + e) // 2
    ans = input(f"Is your number greater than {mid}? (y/n): ").lower()
    if ans == "y":
        s = mid + 1
    else:
        e = mid
print("I knew it!! The number you thought of is ",s,"!")
print("Thanks for playing!")
