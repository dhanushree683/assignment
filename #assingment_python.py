#assingment
#incresing and decresing triangle pattern
n = int(input("Enter number of rows: "))

for i in range(1, n + 1):
    print("*" * i)

for i in range(n - 1, 0, -1):
    print("*" * i)


#sum of list in elements
lst = list(map(int, input("Enter numbers: ").split()))
print("Sum =", sum(lst))

#string reverse
s = input("Enter a string: ")
print("Reversed string:", s[::-1])


#matrix row sum
rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))

matrix = []
for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

for i in range(rows):
    print("Sum of row", i + 1, "=", sum(matrix[i]))


#diamond pattern
n = int(input("Enter rows: "))

for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))

for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "*" * (2 * i - 1))


#second largest number in list
lst = list(map(int, input("Enter numbers: ").split()))
lst = list(set(lst))
lst.sort()
print("Second largest:", lst[-2])



#character sequence
start = input("Enter starting character: ")
end = input("Enter ending character: ")

for i in range(ord(start), ord(end) + 1):
    print(chr(i), end=" ")



#non repeating character
s = input("Enter string: ")

for ch in s:
    if s.count(ch) == 1:
        print("First non-repeating character:", ch)
        break


#diagonal sum
n = int(input("Enter size of square matrix: "))
matrix = []

for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

sum_diag = 0
for i in range(n):
    sum_diag += matrix[i][i]

print("Diagonal sum:", sum_diag)


#largest unique substring
s = input("Enter string: ")
result = ""
max_str = ""

for ch in s:
    if ch in result:
        result = result[result.index(ch)+1:]
    result += ch
    if len(result) > len(max_str):
        max_str = result

print("Largest unique substring:", max_str)


#Spiral Traversal of Matrix (Runtime Input)
rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))

matrix = []
for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

top, bottom = 0, rows - 1
left, right = 0, cols - 1

while top <= bottom and left <= right:
    for i in range(left, right + 1):
        print(matrix[top][i], end=" ")
    top += 1

    for i in range(top, bottom + 1):
        print(matrix[i][right], end=" ")
    right -= 1

    if top <= bottom:
        for i in range(right, left - 1, -1):
            print(matrix[bottom][i], end=" ")
        bottom -= 1

    if left <= right:
        for i in range(bottom, top - 1, -1):
            print(matrix[i][left], end=" ")
        left += 1



#Matrix Transpose
rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))

matrix = []
for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

for i in range(cols):
    for j in range(rows):
        print(matrix[j][i], end=" ")
    print()


#Rotate Matrix by 90 Degrees
n = int(input("Enter size of square matrix: "))
matrix = []

for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

for i in range(n):
    for j in range(n - 1, -1, -1):
        print(matrix[j][i], end=" ")
    print()



#pattern sheet
n = int(input("Enter rows: "))

for i in range(1, n + 1):
    print(str(i) * i)


#Frequency-Based String Toolkit
s = input("Enter string: ")
freq = {}

for ch in s:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

for key, value in freq.items():
    print(key, "=", value)    

