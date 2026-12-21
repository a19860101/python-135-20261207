
# 功能:(,轉換貨幣,匯率)
currencies = {
    '1': ('台幣', '美金', 32),
    '2': ('美金', '台幣', 32),
    '3': ('台幣', '日幣', 0.21),
    '4': ('日幣', '台幣', 0.21),
}
# 顯示功能表
def show_menu():
    print('--------匯率換算程式----------')
    for key, value in currencies.items():
        print(f'{key}.{value[0]}轉{value[1]}，目前匯率 {value[2]}')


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

get_amount()