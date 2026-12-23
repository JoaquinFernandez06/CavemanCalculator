# CavemanCalculator
The Caveman Calculator was a personal coding challenge I came up for myself: create a functional calculator using no math except += 1 and -= 1. Using these constraints I was able to create the following methods (all bigger math is done using these smaller methods):
### Positive Integer Addition (x + y)
A straightforward for loop that adds 1 to x y times.
### Positive Integer Subtraction (x - y)
Same as addition but subtracting 1
### Positive Integer Multiplication (x * y)
Uses a loop to add x to itself y times
### Positive Integer Division (x / y)
Uses a loop to subtract y from x until x < y. This produces a rounded down result as is standard for most languages.
### Positive Integer Modulus (x % y)
Subtracts the result of the previous method from the original x to return the remainder of x / y.
### Positive Integer Exponentiation (x ^ y)
Uses a loop to multiply x by itself y times.

#### The above methods all work if x is negative but break if y is negative.

## String Manipulation Methods
The following methods still rely on the basic +=1 and -=1. However they also use string methods on the operands to increase the calculator's mathematical capabilities.
### Absolute Value |x|
Absolute value can be calculated using an earlier method (e.g. subtract(0, x)), but then that method couldn't use the absolute value method, so instead I just removed the "-" from negative numbers.
### Negative Addition and Subtraction (x + -y and x - -y)
Using the absolute value method, negative math can be performed by calling the opposite operation on the absolute value of y.
### Negative Multiplication (x * -y)
Same as positive multiplication but now repeated subtraction is used instead of addition.
### Negative Division
Reversing the operation doesn't work for division, so sign data is saved at the beginning, operations are done with absolute values, and then the sign data is restored at the end.
### Decimal Multiplication
Saves the combined number of decimal places using a helper method, then removes the decimal points, performs integer multiplication, and then restores the decimal point to its proper location. Can be really slow, for example 4.235 * 5.678 would involve performing +=1 4235 * 5678 times. Because this method relies on the earlier multiplication method, negative functionality is already built in.
### Decimal Division (Long Division)
Performs long division the same way as a human, parsing the dividend and adding the next digit to the modulus of the last digit. Currently the method goes to 5 decimal places beyond the number of places in the dividend, but the number is easily adjustable. Like integer division, sign data is ignored and resolved at the end.
### Decimal Addition and Subtraction
Decimal addition and subtraction are similar to decimal multiplication in that they eliminate the decimal point, perform integer math, and then restore the decimal point. The difference is that x and y must have the same number of decimal places, so these methods add 0's to the end to make the numbers match before addition. Negative functionality is built in.
### Negative Exponentiation
Same as normal exponentiation except 1 is long divided by the result.
