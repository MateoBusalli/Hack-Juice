import string
import itertools

with open("password.txt", "w") as f:
    count = 0
    for num_digits in range(4, 11):
        for digits in itertools.product(string.digits, repeat=num_digits):
            for special in '@$!%*?&':
                word = "Support" + ''.join(digits) + special
                if len(word) >= 12 and len(word) <= 30:
                    count += 1
                    print(f"{count}: {word}")
                    f.write(word + "\n")
                word = "support" + ''.join(digits) + special
                if len(word) >= 12 and len(word) <= 30:
                    count += 1
                    print(f"{count}: {word}")
                    f.write(word + "\n")