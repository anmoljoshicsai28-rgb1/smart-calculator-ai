def smart_calculator():
    print("🧮 Smart Calculator (AI Style)")
    print("Type 'exit' to quit\n")

    while True:
        user_input = input("Enter calculation: ")

        if user_input.lower() == "exit":
            print("Goodbye 👋")
            break

        try:
            result = eval(user_input)
            print("Result:", result)

            if "*" in user_input:
                print("💡 Multiplication detected!")
            elif "/" in user_input:
                print("💡 Division detected!")
            elif "+" in user_input:
                print("💡 Addition detected!")

        except:
            print("❌ Invalid input")

smart_calculator()
