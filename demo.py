i=1
while i<=10:
    print(i)
    i+=1



a=[1, 2, 3, 4, 5]
total=0
for i in a:
    total+=i
    print("sum=", total)



rows=5
for i in range(1,rows+1):
    for j in range(1,i+1):
        print("*", end= " ")
    print()



rows=5
for i in range(rows,0,-1):
    for j in range(1,i+1):
        print("*", end= " ")
    print()



int=int(input("Enter a  number: "))
if int%2==0:
    print("the number is even")
else:
    print("the number is odd")





print("palvi \n" *5)


name=input("Enter your name:")
i=int(input("Enter a number: "))

if  i >=90:
    print("grade a")
elif i >=80:
    print("grade b")
elif i >=70:
    print("grade c")
elif i >=60:
    print("grade d")
else:
    print("grade f")

print("student:",name)



















        
    

     




