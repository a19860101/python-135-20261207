import os

# os.mkdir('test')
# os.makedirs('test', exist_ok=True)
# with open('test/123.txt','a',encoding='utf-8')as f:
#     f.write('hello world')

# 移除資料夾
# os.removedirs('test')
# os.rmdir('test')

# print(os.listdir())
# print(os.listdir('../1228'))

data = os.listdir()
for item in data:
    print(item)