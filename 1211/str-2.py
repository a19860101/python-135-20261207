t = 'hello PyThon!!'

# length
# len() 字串長度
# print(len(t))

# upper()
print(t.upper())
# lower()
print(t.lower())
# title()
print(t.title())
# capitalize()
print(t.capitalize())

print(' hello         '.strip())
print(' hello         '.lstrip())
print(' hello         '.rstrip())

print(t)
print(t.replace('PyThon', 'JavaScript'))

# find()
# 尋找文字所在的索引值
print(t.find('o'))
print(t.find('z'))
print(t.find('hello'))
print(t.find('PyThon'))

# index()
# 尋找文字所在的索引值
# print(t.index('o'))
# print(t.index('z'))
# print(t.index('hello'))
# print(t.index('PyThon'))

a = 'a123'
print(not a.isdigit())

