#program to print all the prime numbers between a range entered by the user
lower=int(input("Enter the fist number in the range:"))
upper=int(input("Enter the last number in the range:"))
print(f"The prime numbers between the {lower} and {upper} are:")
#outer loop-print the numbers within the range
for num in range(lower,upper+1):
    if num>1:
        for i in range(2,num):#print the prime numbers
            #check if a number is prime
            if num%i ==0:#not a prime number
                break#end the loop
        else:
            #print the number
            print(num)
