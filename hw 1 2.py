import random
import string
def random_letters(n):
    for _ in range(n):
        yield random.choice(string.ascii_letters)
for letter in random_letters(10):
    print(letter, end=" ")