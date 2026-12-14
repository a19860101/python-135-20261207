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
        for todo in todos:
            print(todo)
    elif choice == '3':
        print('未完成')
    elif choice == '4':
        print('未完成')
    else:
        print('請輸入正確的功能！')

