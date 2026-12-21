# def hello():
#     print('hello world!!')

# 引數
# def hello(name):
#     print(f'Hello {name}')
#
# hello('John')
# hello('Michael')
# hello('Bob')

def payment(price, tax=1.05):
    print(price * tax)

payment(200)
payment(200, 1.08)

def calc(a,b):
    return a+b

q = calc(1,2)

print(q)

