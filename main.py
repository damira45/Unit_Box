def unit_converter():
    print("\n--- Unit Converter ---")
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C = {fahrenheit:.2f}°F")


def main():
    while True:
        print("\n===== UnitBox =====")
        print("1. Unit Converter")
        print("2. Number Guessing Game")
        print("3. Exit")

        choice = input("Choose an option (1-3): ")

        if choice == "1":
            unit_converter()
        elif choice == "2":
            print("Number Guessing Game coming soon...")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()