# 匯率換算小程式
# 功能:(原始貨幣, 轉換貨幣,匯率)
currencies = {
    '1': ('台幣', '美金', 32),
    '2': ('美金', '台幣', 32),
    '3': ('台幣', '日幣', 0.21),
    '4': ('日幣', '台幣', 0.21),
    '5': ('台幣', '港幣', 4.271),
    '6': ('港幣', '台幣', 4.271),
}
# 顯示功能表
def show_menu():
    print('--------匯率換算程式----------')

    for key, value in currencies.items():
        print(f'{key}.{value[0]}轉{value[1]}，目前匯率 {value[2]}')
    print('Q.結束程式')

# 取得使用者輸入金額
def get_amount():
    while True:
        try:
            amount = float(input(f'請輸入金額：'))
            if amount > 0:
                return amount
            print('金額必須大於0')
        except ValueError:
            print('請輸入正確的數字!')

# 取得匯率。若使用者輸入則為使用者的匯率；反之為預設匯率
def get_rate(default_rate):
    while True:
        try:
            rate = input(f'請輸入匯率(預設為{default_rate})：')
            rate = float(rate or default_rate)
            if rate > 0:
                print(f'匯率{rate}')
                return rate
            print('匯率必須大於0')
        except ValueError:
            print('請輸入正確的匯率')

def exchange(amount, rate, source):
    if source == '台幣':
        return amount / rate
    else:
        return amount * rate

def main():
    while True:
        show_menu()

        mode = input('請選擇功能：').strip().upper()

        if mode=='Q':
            print('程式結束!')
            break

        if mode not in currencies:
            print('沒有該項功能!')
            continue

        source, target, default_rate = currencies[mode]

        amount = get_amount()
        rate = get_rate(default_rate)

        result = exchange(amount, rate, source)

        print(f'{amount:,}{source} = {result:,.2f}{target}')
        print(f'{amount:,}{source} = {result}{target}')

if __name__ == '__main__':
    main()