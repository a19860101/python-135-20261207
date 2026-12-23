number = 12345.54321

# 數值格式化
print(f'{number:.1f}')
print(f'{number:.2f}')
print(f'{number:.2f}')
print(f'{number:.0f}')
print(f'{number:,}')
print(f'{number:_}')

# 百分比
rate = 0.4513
print(f'{rate:%}')
print(f'{rate:.2%}')
print(f'{rate:.1%}')
print(f'{rate:.0%}')

# 補零
x = 123
print(f'{x:05d}')
print(f'{x:010d}')
print(f'{x:02d}')

# 寬度與對齊
s = 'python'
print(f'|{s:20}|')
print(f'|{s:>20}|')
print(f'|{s:<20}|')
print(f'|{s:^20}|')
print(f'|{s:+^20}|')
print(f'|{s:!<20}|')
print(f'|{s:=>20}|')

title='匯率換算小程式'
print(f'|{title:-^30}|')
