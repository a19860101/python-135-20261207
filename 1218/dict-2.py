user = {
    'name': 'John',
    'mail': 'asdfasdf@gmail.com',
    'phone': '0987654321'
}

print(user['name'])
print(user.get('name'))

user['age'] = 20
user['skill'] = 'Math'
print(user)