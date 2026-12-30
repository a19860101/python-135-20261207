import os

os.mkdir('test')

with open('test/123.txt','a',encoding='utf-8')as f:
    f.write('hello world')

