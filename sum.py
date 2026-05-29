def toAddSum(num1,num2):
  return num1+num2
n1=int(input("Enter the first number: "))
n2=int(input("Enter the second number: "))
sum=toAddSum(n1,n2)
print(sum)
print("The sum of",n1,"and",n2,"is",sum)
print("The sum of {} and {} is {}".format(n1,n2,sum))
print(f"The sum of {n1} and {n2} is {sum}")

