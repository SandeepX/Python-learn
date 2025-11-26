import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ' '.join(random.choice(characters) for _ in range(length))
    return password

def main():
    print("\n Password generator")

    try:
        length = int(input("Enter password length: "))
        if length < 8:
            print("Password length should be at least 8 characters.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    password = generate_password(length)
    print(f"\nGenerated Password: {password}")

if __name__ == "__main__":
    main()
