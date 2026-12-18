user = {
    'name': 'John',
    'mail': 'asdfasdf@gmail.com',
    'phone': '0987654321'
}

# print(user['name'])
# 安全取值，若值不存在回傳None
# print(user.get('name'))

# 新增資料
user['skill'] = 'Math'
user['age'] = 20
# print(user)

# 刪除
# del user['age']
# user.pop('skill')

# 修改
user['name'] = 'MARY'
print(user)