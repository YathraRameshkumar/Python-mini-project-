"""
Cloud Console - Login / Sign up and user type (IAM vs Root).
"""

import data
import utils


def _find_user_by_email(email):
    email_lower = email.strip().lower()
    for u in data.users:
        if u["email"].lower() == email_lower:
            return u
    return None


def signup():
    utils.print_header("Sign Up")
    while True:
        email = utils.read_non_empty("Email: ").strip().lower()
        if not utils.is_valid_email(email):
            print("Enter a valid email (e.g. user@example.com).")
            continue
        if _find_user_by_email(email):
            print("This email is already registered. Try Login instead.")
            return None
        break
    password = utils.read_non_empty("Password: ")
    user_type = utils.read_choice("User type (1=IAM, 2=Root): ", ["1", "2"])
    user_type = "root" if user_type == "2" else "iam"
    user = {"email": email, "password": password, "user_type": user_type}
    data.users.append(user)
    data.current_user = user
    print("\nAccount created. You are logged in.")
    return user


def login():
    utils.print_header("Login")
    email = utils.read_non_empty("Email: ").strip().lower()
    password = utils.read_non_empty("Password: ")
    user = _find_user_by_email(email)
    if not user or user["password"] != password:
        print("Invalid email or password.")
        return None
    data.current_user = user
    print(f"\nWelcome back, {user['email']} ({user['user_type'].upper()} user).")
    return user


def logout():
    data.current_user = None


def get_current_user():
    return data.current_user


def is_root():
    u = data.current_user
    return u is not None and u.get("user_type") == "root"
