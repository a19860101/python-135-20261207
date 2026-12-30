# f = open('1230.txt', 'w', encoding='utf-8')
# f.write('hello world!!')
# f.close()

with open('1230.txt', 'w', encoding='utf-8')as f:
    f.write('hello world!!')

print(f.closed)