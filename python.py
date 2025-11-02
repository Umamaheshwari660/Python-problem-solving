# 1️⃣ Prime Number


# 2️⃣ Palindrome

num = 121
if str(num) == str(num)[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")




# 3️⃣ Factorial

fact = 1
n = 5
for i in range(1, n+1):
    fact *= i
print(fact)


# 4️⃣ Armstrong Number



# 5️⃣ Basic Patterns
# ⭐ Right Triangle
for i in range(1,6):
    print('*'*i)

# ⭐ Pyramid
for i in range(1,6): 
    print(' '*(5-i)+'* '*i)

# ⭐ Inverted
for i in range(5,0,-1):
    print('*'*i)


# 6️⃣ Fibonacci Series
a, b = 0, 1
for i in range(5):
    print(a)
    a, b = b, a + b



# 7️⃣ Highest Number in Array

arr=[3,7,2,9,5]
print(max(arr))


# 8️⃣ Lowest Number in Array
arr=[3,7,2,9,5]
print(min(arr))


# 9️⃣ Bubble Sort
arr=[64,34,25,12,22,11,90]
for i in range(len(arr)):
    for j in range(len(arr)-1-i):
        if arr[j]>arr[j+1]: arr[j],arr[j+1]=arr[j+1],arr[j]
print(arr)


# 🔟 Transpose of Matrix
mat=[[1,2,3],[4,5,6]]
print([list(x) for x in zip(*mat)])

# 11. Reverse a String

word = "hello"
print(word[::-1])
