# 1. Merging Two Lists
# ✅ Example:
# list1 = [1, 2, 3]
# list2 = [4, 5, 6]

# # Method 1: Using +
# merged = list1 + list2
# print("Merged List:", merged)


# Output:

# Merged List: [1, 2, 3, 4, 5, 6]

# ✅ Another Way – Using extend()
# list1 = [1, 2, 3]
# list2 = [4, 5, 6]

# list1.extend(list2)
# print("Merged List:", list1)

# 📘 2. Merging Two Dictionaries
# ✅ Example (Python 3.9+)
# dict1 = {'a': 1, 'b': 2}
# dict2 = {'b': 3, 'c': 4}

# merged = dict1 | dict2
# print("Merged Dictionary:", merged)


# Output:

# Merged Dictionary: {'a': 1, 'b': 3, 'c': 4}

# ✅ Example (for older Python versions)
# dict1 = {'a': 1, 'b': 2}
# dict2 = {'b': 3, 'c': 4}

# merged = {**dict1, **dict2}
# print("Merged Dictionary:", merged)

# 📄 3. Merging Two Strings
# ✅ Example:
# s1 = "Hello"
# s2 = "World"

# merged = s1 + " " + s2
# print("Merged String:", merged)


# Output:

# Merged String: Hello World

# 📁 4. Merging Two Files
# ✅ Example:
# with open("file1.txt", "r") as f1, open("file2.txt", "r") as f2, open("merged.txt", "w") as f3:
#     f3.write(f1.read())
#     f3.write("\n")
#     f3.write(f2.read())

# print("Files merged successfully!")

# 📚 5. Merging Two Lists of Dictionaries
# ✅ Example:
# data1 = [{'id': 1, 'name': 'Uma'}]
# data2 = [{'id': 2, 'name': 'Mahesh'}]

# merged = data1 + data2
# print("Merged Data:", merged)


# Output:

# Merged Data: [{'id': 1, 'name': 'Uma'}, {'id': 2, 'name': 'Mahesh'}]
