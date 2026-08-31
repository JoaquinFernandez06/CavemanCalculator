#TODO:
#Negative functionality for all functions
#Decimal multiplication

#A helper function for decimal multiplication
def numDecimalPlaces(a):
    if "." in str(a):
        return len(str(a)) - str(a).find(".") - 1
    return 0

#A helper function for many methods
def absolute(a):
    if a < 0:
        return 0 - a
    return a


def add(a, b):
    #Negative addition
    if b < 0:
        return subtract(a, absolute(b))
    for i in range(b):
        a += 1
    return a


def subtract(a, b):
    #Negative subtraction
    if b < 0:
        return add(a, absolute(b))
    for i in range(b):
        a -= 1
    return a


def multiply(a, b):
    p = 0
    if b >= 0:
        for i in range(b):
            p = add(p, int(a))
    #Negative multiplication
    else:
        for i in range(absolute(b)):
            p = subtract(p, int(a))
    return p

# def multiplyDecimal(a, b):
#     #make number of decimal places match
#     while numDecimalPlaces(a) < numDecimalPlaces(b):
#         a += "0"
#     while numDecimalPlaces(b) < numDecimalPlaces(a):
#         b += "0"
#     numDecimals = add(numDecimalPlaces(a), numDecimalPlaces(b))


def divide(a, b):
    q = 0
    while subtract(a, b) >= 0:
        q += 1
        a = subtract(a, b)
    return q


def remainder(a, b):
    return subtract(a, multiply(b, divide(a, b)))


def power(a, b):
    p = 1
    for i in range(absolute(b)):
        p = multiply(p, a)
    return p

#All non-incremental addition done in this method is string concatenation, not math
def longDivide(a, b):
    digit = 0
    result = ""
    dividend = int(str(a)[digit])
    while digit < len(str(a)):
        answerDig = divide(dividend, b)
        result += str(answerDig)
        digit += 1
        preDiv = subtract(dividend, multiply(answerDig, b))#TODO: Could be replaced by remainder?
        if not digit == len(str(a)):
            if str(a)[digit] == ".":
                result += "."
                digit+=1
            dividend = int(str(preDiv) + str(a)[digit])
        else:
            dividend = int(str(preDiv) + "0")
    if not "." in result:
        result += "."
    #Decimal division to ten places
    for i in range(10):
        answerDig = divide(dividend, b)
        result += str(answerDig)
        dividend = int(str(subtract(dividend, multiply(answerDig, b))) + "0")
    return float(result)


def main():
    while True:
        print("Select an operation:\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Integer Division")
        print("5. Long Division\n6. Remainder Division\n7. Exponentiation")
        selection = int(input())
        print("Enter the first number: ", end="")
        num1 = float(input())

        if selection == 1:
            print("Enter the second number: ", end="")
            num2 = int(input())
            print(f"Output: {add(num1, num2)}", end="")

        if selection == 2:
            print("Enter the number to be subtracted: ", end="")
            num2 = int(input())
            print(f"Output: {subtract(num1, num2)}", end="")

        if selection == 3:
            print("Enter the second number: ", end="")
            num2 = int(input())
            print(f"Output: {multiply(num1, num2)}", end="")

        if selection >= 4 and selection <= 6:
            print("Enter the divisor: ", end="")
            num2 = int(input())
            print(f"Output: {longDivide(num1, num2)}", end="")
            if selection == 6:
                print(f" remainder {remainder(num1, num2)}", end="")

        if selection == 6:
            print("Enter the power you want to raise it to: ", end="")
            num2 = int(input())
            if num2 >= 0:
                print(f"Output: {power(num1, num2)}", end="")
            else:
                print(f"Output: 1/{power(num1, num2)}", end="")

        print("\n")


if __name__ == "__main__":
    main()