# 功能:(,轉換貨幣,匯率)
currencies = {
    '1': ('台幣', '美金', 32),
    '2': ('美金', '台幣', 32),
    '3': ('台幣', '日幣', 0.21),
    '4': ('日幣', '台幣', 0.21),
}

def show_menu():
    print('--------匯率換算程式----------')
    for key, value in currencies.items():
        print(f'{key}.{value[0]}轉{value[1]}，目前匯率 {value[2]}')


show_menu()