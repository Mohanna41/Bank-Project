users_info = {
    "reyhaneh.h": {"password": "abcd@1234"},
    "mohanna.g": {"password": "abcd@1235"},
    "haniyeh.g": {"password": "abcd@1236"},
}

username = input("Enter your username: ")
login_attempts = 0

if username in users_info:
    while login_attempts < 3:
        password = input("Enter your password: ")
        if users_info[username]["password"] == password:
            print(f"You have successfully logged in to the Bank System.")
            break
        else:
            login_attempts += 1
            print(
                f"Password is incorrect. You have {3 - login_attempts} attempts left."
            )

    if login_attempts == 3:
        print(f"Your account is locked now.")
else:
    print(f"There is no account dedicated to the entered username.")
