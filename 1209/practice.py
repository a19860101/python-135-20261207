dollar = float(input('請輸入台幣金額：'))
#input()的結果都是字串，所以要運算的話要轉換成float或是int
# dollar = float(dollar)

# rate = 33
rate = float(input('請輸入匯率：'))

print(dollar / rate)