mode = input('''
請選擇要用的功能台幣轉美金按1、美金轉台幣按2：
''')

dollar = float(input('請輸入金額：'))

if mode == '1':
    print(dollar / 33)
elif mode == '2':
    print(dollar * 33)