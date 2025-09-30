#given a number n for each interger i in the range from 1 to n 
# inclusive print one value per line as follows, 
# 1. If I is a multiple of both 3 and 5, print FizzBuzz. 
# 2. if I is multipole of 3 but not 5 print Fizz. 
# 3. If I is multiple of 5 but not 3 print Buzz. 
# 4. If I is not multiple of 3 or 5 print the value of I

def fizz_buzz(n):
    result = []
    for i in range(1,n+1):
        if i % 3 ==0 and i % 5 ==0:
            result.append("FizzBuzz")
        elif i % 3 ==0:
            result.append("Fizz")
        elif i % 5 ==0:
            result.append("Buzz")
        else:
            result.append(str(i)) # store number for easy comparison
    return result

#example Usage
n= int(input("Enter A Number: "))
output = fizz_buzz(n)

#print one value per line
for val in output:
    print(val)

        
