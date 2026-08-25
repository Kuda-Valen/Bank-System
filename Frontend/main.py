from Services.authentication import login

if __name__ == "__main__":

    while True:
        print("\n--ATM System--\n")
        print("1. Login")
        print("5. Exit")

        try:
            option = int(input("\nChoose an Option: "))

            if option == 1:
                login()

            elif option == 5:
                print("\nExiting...")
                break

            else:
                print("Invalid Option. Select a Valid Option..")

        except ValueError as e:
            print(f"Encountered Input Error: {e}")