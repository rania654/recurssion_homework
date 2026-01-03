import random

n1 = random.randint(1,5)
n2 = random.randint(1,3)

def power(a, b):
    if b == 0:
        return 1
    else:
        return a * power(a, b - 1)

print("Hello!!😃")
ans = int(input(f"Can you guess {n1} to the power of {n2} ?🤨 "))

if ans == power(n1, n2):
    print("YAY!!😁 You got it right!!")
else:
    print(f"Sorry but the answer was {power(n1,n2)}😞")
    print("Good luck next time!!😄")
    