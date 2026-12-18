# 字典 dictionary

user = {
    'name': 'John',
    'mail': 'asdfasdf@gmail.com',
    'phone': '0987654321'
}

print(user)
print(user['name'])
print(user['mail'])
print(user['phone'])

user2 = dict(name='mary', mail='asdfddd@gmail.com', phone='0987654321')
print(user2)
print(user2['name'])
print(user2['mail'])
print(user2['phone'])

# print(user.keys())
# print(user.values())
# print(user.items())

for k in user.keys():
    print(k)

for v in user.values():
    print(v)

for k,v in user.items():
    print(f'{k}: {v}')