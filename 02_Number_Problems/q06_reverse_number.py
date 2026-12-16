"""
Q06: Reverse the digits of an integer without converting it to a string.

Problem:
Reverse the digits of an integer without converting it to a string.

Sample input:
1234

Expected output:
4321

Your task:
Write a Python solution below. Test it with the sample and at least
two additional test cases of your own.
"""

# TODO: Write your solution here

n= 12345

# if the n is negative we separate the sign first(-1) else it stays (1)
sign = -1 if n < 0 else 1

# make the n a positive value
n = abs(n)

result = 0

# loop checks if the number is greater than 0
while(n > 0):
    # separate the last digit
    last_digit =  n % 10
    
    #Add the last digit to result .(for explanation scroll to the bottom...!)     
    result = result * 10 + last_digit

    n = n//10
    print(n)
    
# if the input was negative we convert back the result to negative by multiplying it with sign variable
result = result * sign    
print(result)
print(type(result))



# Q:why multiply the result by 10 before adding the last digit to result? A: because if i directly add to the last digit that is already in the result varibale it will perform normal addition and my number will be changed suppose the input is "123" in the first iteration the "3" comes out as last digit from "n % 10" and then "result + 3" = "3" then in the next iteration the "2" comes out as last digit then we add it to result "result + 2 " = "5" now the both digits that i extracted are gone this is why we use "result * 10 + last_digit". Now suppose that the result has number "3" as last digit added now in the second iteration "2" comes out and before adding it to the result we multiply the result(3) by 10 which shifts the existing digit one decimal position to the left, creating an emty units position for the next digit "30" then we add the current number and it becomes "32" 

# if the input ends with 0s then the output will not keep them as int type does not keep leading 0s