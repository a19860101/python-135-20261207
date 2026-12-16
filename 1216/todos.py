todos = ['買菜','洗衣服']

while True:
    choice = input('''
        === 請選擇功能 ===
        1. 新增待辦事項
        2. 查看待辦事項
        3. 刪除待辦事項
        4. 清空待辦事項
        5. 結束程式
    ''')
    if choice == '5':
        print('結束程式')
        break
    if choice == '1':
        item = input('請輸入待辦事項：')
        todos.append(item)
        print('待辦事項已新增!')
    elif choice == '2':
        if len(todos) == 0:
            print('==目前沒有待辦事項==')
        else:
            print('==我的待辦事項==')
            for i,todo in enumerate(todos):
                print(f'{i+1}.{todo}')
    elif choice == '3':
        if len(todos) == 0:
            print('==目前沒有待辦事項==')
        else:
            for i,todo in enumerate(todos):
                # print(str(i+1) + '.' + todo)
                print(f'{i+1}.{todo}')
            d = input('請輸入要刪除的編號:')
            if d.isdigit():
                if 0 < int(d) <= len(todos):
                    todos.pop(int(d) - 1)
                    print('資料已刪除')
                else:
                    print('沒有該項目')
            else:
                print('請輸入正確的數字')


    elif choice == '4':
        todos.clear()
        print('待辦事項已清空!')
    else:
        print('請輸入正確的功能！')

