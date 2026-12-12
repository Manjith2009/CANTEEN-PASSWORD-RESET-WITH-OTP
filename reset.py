# reset.py
# Canteen Password Reset with OTP

import random


def load_customers():
    customers = {}

    try:
        with open("canteen.txt", "r") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                parts = line.split(",")

                if len(parts) != 3:
                    continue

                college_id, mobile, password = parts

                customers[college_id] = {
                    "mobile": mobile,
                    "password": password
                }

    except FileNotFoundError:
        print("Error: canteen.txt file not found.")

    except OSError:
        print("Error reading customer records.")

    return customers


def save_customers(customers):
    try:
        with open("canteen.txt", "w") as file:

            for college_id, details in customers.items():

                file.write(
                    college_id + "," +
                    details["mobile"] + "," +
                    details["password"] + "\n"
                )

        return True

    except OSError:
        print("Error saving customer records.")
        return False


def generate_otp():
    return str(random.randint(100000, 999999))


def validate_password(password):
    if len(password) < 8:
        print("Password must contain at least 8 characters.")
        return False

    if not any(char.isdigit() for char in password):
        print("Password must contain at least one digit.")
        return False

    return True


def reset_password():

    customers = load_customers()

    if not customers:
        print("No customer records available.")
        return

    print("\n----- CUSTOMER VERIFICATION -----")

    college_id = input("Enter College ID: ").strip()
    mobile = input("Enter registered mobile number: ").strip()

    # Verify customer details
    if college_id not in customers:
        print("Invalid College ID.")
        return

    if customers[college_id]["mobile"] != mobile:
        print("Mobile number does not match.")
        return

    print("\nCustomer verified successfully!")

    # Generate OTP
    otp = generate_otp()

    print("\nYour OTP is:", otp)
    print("(Demo project: OTP is displayed on screen.)")

    # OTP verification
    verified = False

    for attempt in range(3):

        entered_otp = input("Enter 6-digit OTP: ").strip()

        if entered_otp == otp:
            verified = True
            print("OTP verified successfully!")
            break

        else:
            print("Incorrect OTP.")

    if not verified:
        print("OTP verification failed. Start again.")
        return

    # Password reset
    old_password = customers[college_id]["password"]

    for attempt in range(3):

        new_password = input("\nEnter new password: ")

        if not validate_password(new_password):
            continue

        if new_password == old_password:
            print("New password must differ from old password.")
            continue

        confirm_password = input("Confirm new password: ")

        if new_password != confirm_password:
            print("Passwords do not match.")
            continue

        # Save new password
        customers[college_id]["password"] = new_password

        if save_customers(customers):
            print("\n================================")
            print("PASSWORD RESET SUCCESSFUL!")
            print("College ID:", college_id)
            print("Your new password has been saved.")
            print("================================")

        else:
            print("Password could not be saved.")

        return

    print("\nPassword reset failed. Try again later.")  