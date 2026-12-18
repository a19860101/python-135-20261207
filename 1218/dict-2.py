user = {
    'name': 'John',
    'mail': 'asdfasdf@gmail.com',
    'phone': '0987654321'
}

# print(user['name'])
# 安全取值，若值不存在回傳None
# print(user.get('name'))

# 新增資料
# user['skill'] = 'Math'
user['age'] = 20
print(user)

# 更新資料 update()
# user['skill'] = 'history'
# user.update({'skill':'history','address':'asdf'})

# setdefault()
user.setdefault('skill', 'History')
# 若存在，維持預設值；不存在就新增

# 刪除
# del user['age']
# user.pop('skill')

# 修改
# user['name'] = 'MARY'

# 清空 clear()
# user.clear()

# 計算長度len
print(len(user))
print(user)