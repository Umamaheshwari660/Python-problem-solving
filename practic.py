#1. for loop
for i in range(5):
    print(i)
print("---------------------------")


#2 Print numbers from 1 to 5
for i in range(1,6):
    print(i)
print("---------------------------")


# 3.Print even numbers from 0 to 10
for i in range(0,11,2):
    print(i)
print("---------------------------") 

 
#4. Print numbers in reverse (5 to 1)
for i in range(5,0,-1):
    print(i)
print("---------------------------")


#5  Print square of numbers from 1 to 5
for i in range(1,8):
    print(i * i)
print("-----------------------")


# 5
for i in range(6):
    print("uma")
print("-----------------------")


#6  Print a name 3 times
for i in range(3):
    print("swapna,uma,chandhu")
print("---------------------------")


#7 Print "Hello World" 5 times
for i in range(5):
    print("Hello World")
print("---------------------------")


# 8.Print numbers with name
for i in range(0,10):
    print(i,"swapna")
print("---------------------------")


#9. Print stars (*) 4 times
for i in range(5):
    print("*")
print("---------------------------") 


#10  Print a line of 5 stars
for i in range(5):
    print("*", end=" ")    
print("---------------------------")


# 11
for i in range(5,10):
    print(i,"hi")   
print("-----------------------------")


# 12
arr=[1,2,3,4,5,6,7,8,9,10]
for i in range(10):
    print(i)   
print("-----------------------------")


# 13
arr=[1,2,3,4,5,]
for i in range(4):
    print(i)
print("-----------------------------")


#14. print all elements in an array
arr=[1,2,3,4,5]
for i in arr:
    print(i)   
print("-----------------------------")


#15. Print square of each number
arr=[1,2,3,4,5,6,7,8]
for i in arr:
    print(i * i)    
print("-----------------------------")


#16. Print only even numbers
arr=[1,2,3,4,5,6,7,8,9,10]
for i in arr:
    if i % 2 ==0:
        print(i)        
print("-----------------------------")


#17. Print names from list
names=["uma","swapna","bhavya"]
for name in names:
    print("hello","hi",name)
print("-----------------------------")


#18  Print elements with position
arr =[10,20,30]
for i in range (len(arr)):
    print(" index",i,"has",arr[i])