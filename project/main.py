from practic import Task1, Matrix

def main():
    while True:
        print("1 – Task 1 (AddRightDigit)")
        print("2 – Task 2 (Matrix)")
        print("0 – Exit")

        choice = input("Your choice: ")

        if choice == "1":
            Task1()

        elif choice == "2":
            Matrix()

        elif choice == "0":
            print("Goodbye")
            break

        else:
            print("Invalid choice. Try again.^^")

if __name__ == "__main__":
    main()