fruits = ['apple', 'banana', 'mango','pineapple','orange']

# print(fruits)
# 透過索引讀取串列
# print(fruits[0])
# print(fruits[2])
# print(fruits[-1])

# 串列切片
# print(fruits[1:3])
# print(fruits[::2])
# print(fruits[::-1])

# for fruit in fruits:
#     print(fruit)

for i,fruit in enumerate(fruits):
    print(i,fruit)

i = 0
for fruit in fruits:
    print(i,fruit)
    i += 1