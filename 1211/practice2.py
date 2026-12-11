while True:
    mode = input('''
請選擇要用的功能
台幣轉美金按1、美金轉台幣按2、台幣轉日幣3、或結束Q：
    ''')

    if mode.upper() == 'Q':
        print('程式結束')
        break

    if not mode.isdigit():
        print('請輸入正確的指令！')
        continue

    if mode == '1':
        dollar = float(input('請輸入台幣金額：'))
        rate = input('請輸入美元匯率（預設為32，按Enter為預設）：') or 32
        print(dollar / float(rate))
    elif mode == '2':
        dollar = float(input('請輸入美金金額：'))
        rate = input('請輸入美元匯率（預設為32，按Enter為預設）：') or 32
        print(dollar * float(rate))
    elif mode == '3':
        dollar = float(input('請輸入台幣金額：'))
        rate = input('請輸入日幣匯率（預設為0.21，按Enter為預設）：') or 0.21
        print(dollar / float(rate))
    else:
        print('沒有該項功能！')