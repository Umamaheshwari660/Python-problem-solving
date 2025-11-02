#1. for loop using range()

for i in range(5):
    print(i)
print("---------------------------")


# 2.Print numbers from 1 to 5
for i in range(1,6):
    print(i)

#     Step-by-step:
# range(1, 6) → means start from 1 and go up to 6 (but not including 6).
# So i will take values: 1, 2, 3, 4, 5.
# Each time the loop runs, it prints the value of i.
print("---------------------------")



#3. Print even numbers from 0 to 10
for i in range(0,11,2):
    print(i)

# Step-by-step:
# range(start=0, stop=11, step=2) → starts at 0, ends before 11, and jumps by 2 each time.
# So it prints every second number: 0, 2, 4, 6, 8, 10.
print("---------------------------") 


 
#4. Print numbers in reverse (5 to 1)
for i in range(5,0,-1):
    print(i)

# 🔁 range(start, stop, step)
# The range() function is used to generate numbers in a loop.
print("---------------------------")

# 5. Print square of numbers from 1 to 8
for i in range(1,8):
    print(i * i)

#     Step-by-step:
# range(5, 0, -1) → start from 5, go down to 1, decreasing by 1.
# The loop stops before reaching 0.

print("-----------------------")




#6  Print a name 3 times
for i in range(3):
    print("swapna,uma,chandhu")

# 🟢 Explanation:
# range(3) → runs the loop 3 times
# Every time it prints the same text
print("---------------------------")



#7 Print "Hello World" 5 times
for i in range(5):
    print("Hello World")

# 🟢 Explanation:
# Loop runs 5 times
# Prints "Hello World" every time
print("---------------------------")


# 8.Print numbers with name
for i in range(0,10):
    print(i,"swapna")

# 🟢 Explanation:
# i goes from 0 to 9
# Each time prints the number and "swapna"
print("---------------------------")


#9. Print stars (*) 5 times
for i in range(5):
    print("*")

# 🟢 Explanation:
# 🔹 range(5) runs the loop 5 times (i = 0 to 4)
# 🔹 In each loop, it prints a single * on a new line.
print("---------------------------") 




#10  Print a line of 5 stars
for i in range(5):
    print("*", end=" ")

# 🟢 Explanation:
# 🔹 end=" " keeps the print on the same line with space.    
print("---------------------------")


# 11.
for i in range(5,10):
    print(i,"hi") 

# 🟢 Explanation:
# 🔹 Starts from 5 and goes till 9
# 🔹 Prints: 5 hi, 6 hi, ..., 9 hi  
print("-----------------------------")

#  for loop with range()
# 12.Print numbers from 0 to 9
arr=[1,2,3,4,5,6,7,8,9,10]
for i in range(10):
    print(i)  


# 🟢 Explanation:
# 🔹 Even though arr is defined, it is not used
# 🔹 range(10) prints numbers 0 to 9 
print("-----------------------------")


# 13.Print index from 0 to 3
arr=[1,2,3,4,5]
for i in range(4):
    print(i)

# 🟢 Explanation:
# 🔹 Only prints index 0 to 3 (not the array values)
# 🔹 Output: 0 1 2 3
print("-----------------------------")

#14  Print elements with position
arr =[10,20,30]
for i in range (len(arr)):
    print(" index",i,"has",arr[i])

 # 🟢 Explanation:
# 🔹 len(arr) gives the size of the list
# 🔹 Prints the position (index) and its value

print("-----------------------------")







# for loop using for-each


#15. print all elements in an array
arr=[1,2,3,4,5]
for i in arr:
    print(i) 

# 🟢 Explanation:
# 🔹 for i in arr: means loop through every element in arr
# 🔹 It prints: 1 2 3 4 5  
print("-----------------------------")


#16. Print square of each number
arr=[1,2,3,4,5,6,7,8]
for i in arr:
    print(i * i)


# 🟢 Explanation:
# 🔹 Each number is multiplied by itself
# 🔹 Output: 1 4 9 16 25 36 49 64    
print("-----------------------------")




#17. Print only even numbers
arr=[1,2,3,4,5,6,7,8,9,10]
for i in arr:
    if i % 2 ==0:
        print(i)

# 🟢 Explanation:
# 🔹 i % 2 == 0 checks if the number is even
# 🔹 Output: 2 4 6 8 10        
print("-----------------------------")


#18. Print names from list
names=["uma","swapna","bhavya"]
for name in names:
    print("hello","hi",name)



# 🟢 Explanation:
# 🔹 Loops through each name in the list
# 🔹 Prints greeting with name:
# hello hi uma, hello hi swapna, etc.
print("-----------------------------")

# 19. For-each loop
arr = [2, 5, 7, 8, 10, 13, 14]
for i in arr:
    print(i)


print("--------------------------------------")



#20. For-each loop
arr = [2,5,7]
for i in arr:
    print(i * 2)

# Explanation: It prints double the value of each number in the list.

print("--------------------------------------")



#21. Print even or odd
numbers=[1,2,3,4]
for num in numbers:
    if num % 2 == 0:
        print(num,"is Even")
    else:
        print(num,"is odd")


print("--------------------------------------")
#22 Add all numbers
arr = [10,20,30]
total = 0
for i in arr:
    total+=i
print("total:", total)