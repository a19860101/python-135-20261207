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