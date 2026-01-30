import math

def intelligent_calculator(query):
    query = query.lower()

    try:
        if "add" in query or "sum" in query:
            numbers = [int(s) for s in query.split() if s.isdigit()]
            return sum(numbers)

        elif "subtract" in query:
            numbers = [int(s) for s in query.split() if s.isdigit()]
            return numbers[0] - numbers[1]

        elif "multiply" in query:
            numbers = [int(s) for s in query.split() if s.isdigit()]
            return numbers[0] * numbers[1]

        elif "divide" in query:
            numbers = [int(s) for s in query.split() if s.isdigit()]
            return numbers[0] / numbers[1]

        elif "square root" in query:
            number = int([s for s in query.split() if s.isdigit()][0])
            return math.sqrt(number)

        elif "power" in query or "raised to" in query:
            numbers = [int(s) for s in query.split() if s.isdigit()]
            return math.pow(numbers[0], numbers[1])

        else:
            return "Sorry, I can't understand that."

    except:
        return "Invalid input!"

print("🤖 Intelligent Calculator")
print("Type 'exit' to stop")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Calculator stopped.")
        break

    result = intelligent_calculator(user_input)
    print("Result:", result)
