#This is the method of finding factorial using function
def fact(n):
    factorial = 1
    while n > 1:
        factorial *= n
        n -= 1
    return factorial

user_input=int(input("Enter a number: "))
print(f"The Factorial of {user_input} is {fact(user_input)}")

#This is the method of finding factorial using function
def fact(num):
    if num == 0:
        return 1
    return num*fact(num-1)
user_input=int(input("Enter a number: "))
print(f"The Factorial of {user_input} is {fact(user_input)}")

