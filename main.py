# main.py
# Canteen Password Reset with OTP

from reset import reset_password


def main():

    while True:

        print("\n===================================")
        print("   COLLEGE CANTEEN SYSTEM")
        print("      PASSWORD RESET")
        print("===================================")

        print("1. Reset Password")
        print("2. Exit")

        try:
            choice = input("\nEnter your choice: ").strip()

            if choice == "1":

                reset_password()

            elif choice == "2":

                print("\nThank you for using our system!")
                print("Program closed.")
                break

            else:

                print("Invalid choice! Enter 1 or 2.")

        except (EOFError, KeyboardInterrupt):
            print("\nProgram terminated safely.")
            break

        except Exception as error:
            print("Unexpected error:", error)


if __name__ == "__main__":
    main()