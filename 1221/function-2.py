def hello(name, age):
    print("Hello " + name + ", you are " + str(age) + " years old.")

# 位置引數
# hello('John', 20)
# 關鍵字引數
hello(age=30, name='BOB')

def test(*args):
    for arg in args:
        print(arg)

test('123',456,'hello','python','asdf','qwer')

def test2(**users):
    for k,v in users.items():
        print(f'{k} : {v}')

test2(name='BOB',age=30, mail='asdf@gmail.com', phone='123')

