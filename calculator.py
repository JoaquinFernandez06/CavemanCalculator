#A helper function for decimal operations
#Input:Pass as string to maintain trailing zeros, pass as number to ignore zeros
def numDecimalPlaces(a):
    # this check prevents numbers like 3.0000 from causing errors in multiplication
    if type(a) != str and int(float(a)) == float(a):
        return 0
    #print(f"{a}a")
    if "." in str(a):
        return subtract(len(str(a)), add(str(a).find("."), 1))
    return 0

#A helper function for many methods
#Every operation uses this method so it can't use an operation
def absolute(a):
    if a < 0:
        return float(str(a)[1:])#return as a string and then each method casts as appropriate
    return float(a)


def add(a, b):
    #Negative addition
    if b < 0:
        return subtract(a, int(absolute(b)))
    for i in range(b):
        a += 1
    return a

def addDecimal(a, b):
    a = str(a)
    b = str(b)
    if not "." in str(a):
        a += "."
    if not "." in str(b):
        b += "."
    while numDecimalPlaces(str(a)) < numDecimalPlaces(str(b)):
        a += "0"
    while numDecimalPlaces(str(a)) > numDecimalPlaces(str(b)):
        b += "0"
    #Save number of decimals
    numDecimals = numDecimalPlaces(str(a))
    #Remove decimal points and add
    a = int(str(a).replace(".", ""))
    b = int(str(b).replace(".", ""))
    s = add(a, b)
    #restore decimal point
    s = str(s)[0:multiply(numDecimals, -1)] + "." + str(s)[multiply(numDecimals, -1):]
    return float(s)

def subtract(a, b):
    #Negative subtraction
    if b < 0:
        return add(a, int(absolute(b)))
    for i in range(b):
        a -= 1
        # if(a % 100000 == 0):
        #     print(a)
    return a

def subtractDecimal(a, b):
    a = str(a)
    b = str(b)
    if not "." in str(a):
        a += "."
    if not "." in str(b):
        b += "."
    while numDecimalPlaces(str(a)) < numDecimalPlaces(str(b)):
        a += "0"
    while numDecimalPlaces(str(a)) > numDecimalPlaces(str(b)):
        b += "0"
    #Save number of decimals
    numDecimals = numDecimalPlaces(str(a))
    #Remove decimal points and add
    a = int(str(a).replace(".", ""))
    b = int(str(b).replace(".", ""))
    s = subtract(a, b)
    #restore decimal point
    s = str(s)[0:multiply(numDecimals, -1)] + "." + str(s)[multiply(numDecimals, -1):]
    return float(s)

def multiply(a, b):
    p = 0
    if b >= 0:
        for i in range(b):
            p = add(p, int(a))
    #Negative multiplication
    else:
        for i in range(int(absolute(b))):
            p = subtract(p, int(a))
    return p

def multiplyDecimal(a, b):
    a = str(a)
    b = str(b)
    #save number of decimal places
    numDecimals = add(numDecimalPlaces(a), numDecimalPlaces(b))
    #Eliminate decimals and multiply
    a = int(str(a).replace(".", ""))
    b = int(str(b).replace(".", ""))
    p = multiply(a, b)
    #Restore decimal
    p = str(p)[0:multiply(numDecimals, -1)] + "." + str(p)[multiply(numDecimals, -1):]
    return float(p)

def divide(a, b):
    if b == 0:
        return "Error - divide by zero"
    na = a < 0
    nb = b < 0
    a = int(absolute(a))
    b = int(absolute(b))
    q = 0
    while subtract(a, b) >= 0:
        q += 1
        a = subtract(a, b)
    if not na == nb:
        return multiply(q, -1)
    return q

def remainder(a, b):
    return int(subtract(a, multiply(b, divide(a, b))))

#All non-incremental addition done in this method is string concatenation, not math
def longDivide(a, b):
    if b == 0:
        return "Error - divide by zero"
    na = a < 0
    nb = b < 0
    a = float(absolute(a))
    b = float(absolute(b))
    # Divisor must be an integer
    while numDecimalPlaces(b) > 0:
        a = multiplyDecimal(a, 10)
        b = multiplyDecimal(b, 10)
    b = int(b)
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
    #Decimal division to five places
    for i in range(5):
        answerDig = divide(dividend, b)
        result += str(answerDig)
        dividend = int(str(subtract(dividend, multiply(answerDig, b))) + "0")
    #Restore the sign
    if not na == nb:
        return float(multiplyDecimal(float(result), -1))
    return float(result)

def power(a, b):
    p = 1
    for i in range(int(absolute(b))):
        p = multiplyDecimal(p, a)
    if(type(a) == int):
        return int(p)
    if b < 0:
        return longDivide(1, p)
    return p



def main():
    while True:
        print("Select an operation:\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Integer Division")
        print("5. Remainder Division\n6. Long Division\n7. Modulus\n8. Exponentiation")
        selection = int(input())
        print("Enter the first number: ", end="")
        num1 = float(input())

        if selection == 1:
            print("Enter the second number: ", end="")
            num2 = float(input())
            if int(num1) == num1 and int(num2) == num2:
                print(f"Output: {add(int(num1), int(num2))}", end="")
            else:
                print(f"Output: {addDecimal(num1, num2)}", end="")

        if selection == 2:
            print("Enter the number to be subtracted: ", end="")
            num2 = float(input())
            if int(num1) == num1 and int(num2) == num2:
                print(f"Output: {subtract(int(num1), int(num2))}", end="")
            else:
                print(f"Output: {subtractDecimal(num1, num2)}", end="")

        if selection == 3:
            print("Enter the second number: ", end="")
            num2 = float(input())
            if int(num1) == num1 and int(num2) == num2:
                print(f"Output: {multiply(int(num1), int(num2))}", end="")
            else:
                print(f"Output: {multiplyDecimal(num1, num2)}", end="")

        if selection >= 4 and selection <= 6:
            print("Enter the divisor: ", end="")
            num2 = float(input())
            if selection < 6:
                print(f"Output: {divide(num1, num2)}", end="")
                if selection == 5:
                    print(f" remainder {remainder(num1, num2)}", end="")
            if selection == 6:
                print(f"Output: {longDivide(num1, num2)}", end="")

        if selection == 7:
            print("Enter the divisor: ", end="")
            num2 = int(input())
            print(f"Output: {remainder(num1, num2)}", end="")

        if selection == 8:
            print("Enter the power you want to raise it to: ", end="")
            num2 = int(input())
            print(f"Output: {power(num1, num2)}", end="")

        print("\n")


if __name__ == "__main__":
    main()