import random
import string
def generate_password(length=12):
    chars = string.ascii_letters + string.digits
    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits)
    ]
    password += [random.choice(chars) for _ in range(length - 3)]
    random.shuffle(password)
    return ''.join(password)
print(generate_password(12))