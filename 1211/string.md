# 字串

## 基礎

### 建立字串

```python
s = 'hello'
s2 = "HELLO"
```

### 字串相加

```python
x = 'hello'
y = 'world'
print(x + y)
# helloworld
```

### 重複字串

```python
print('=' * 30)

# =============================
```

## 字串處理

### 字串索引

每一個字串都有一個位置，這個位置叫做索引。

索引都是從0開始算。

```python
text = 'Python
```

| 字元 | P | y | t | h | o | n |
| -- | - | - | - | - | - | - |
| 索引 | 0 | 1 | 2 | 3 | 4 | 5 |
| 索引 | -6 | -5 | -4 | -3 | -2 | -1 |

```python
print(text[0])
# P

print(text[3])
# h

# 最後一個字
print(text[-1])
# n
```

### 字串切片

`字串[開始位置：結束位置]`

`字串[開始位置：結束位置：間距]`

```python
text = 'Hello Python!!'

print(text[1:4])
# ell
```

#### 從開頭到某個位置

```python
print(text[:4])
# Hell
```

#### 從某個位置到結束

```python
print(text[6:])
# Python!!
```

#### 設定間距

```python
print(text[::2])
# HloPto!
```

#### 字串反轉

```python
print(text[::-1])
# !!nohtyP olleH
```

### 字串長度

計算字串長度。

```python
text = 'hello'
print(len(text))
# 5
```

### 字串方法

#### `upper()`

```python
text = "hello"
print(text.upper())
# HELLO
```

#### `lower()`

```python
text = "HELLO PYTHON"
print(text.upper())
# hello python
```

#### `title()`

```python
text = 'hello python'
print(text.title())
#
```

#### `capitalize()`

```python
text = 'hello python'
print(text.capitalize())
#
```

#### `strip()`

去除前後空白

```python
text = "   hello   "
print(text.strip())
# hello
```

#### `lstrip()`

去除前空白

```python
text = "   hello   "
print(text.lstrip())
# hello   
```

#### `lstrip()`

去除後空白

```python
text = "   hello   "
print(text.rstrip())
#    hello
```

#### `replace()`

取代文字

```python
text = "I like Java"
new_text = text.replace("Java", "Python")
print(new_text)
# I like Python
```
#### `index()`

```python
text = "I love Python"
print(text.index("Python"))
# 7

print(text.index('C++'))
# 回傳Value Error
```

#### `find()`

尋找文字位置

```python
text = "I love Python"
print(text.find("Python"))
# 7
```

> 代表 "Python" 從索引 7 的位置開始。如果找不到，會回傳 -1。

```python
text = "I love Python"
print(text.find("Java"))
# -1
```

#### `count()`

計算文字出現次數

```python
text = "banana"
print(text.count("a"))
# 3
```

#### `startswith()`

判斷是否以某段文字開頭

```python
text = "Python is fun"
print(text.startswith("Python"))
# True
```

#### `endswith()`

判斷是否以某段文字結尾

```python
filename = "photo.jpg"
print(filename.endswith(".jpg"))
# True
```

#### `split()`

字串分割

```python
text = "apple,banana,orange"
fruits = text.split(",")
print(fruits)
# ['apple', 'banana', 'orange']
```

空白切割

```python
text = "I love Python"
words = text.split()
print(words)
# ['I', 'love', 'Python']
```

#### `join()`

串列轉字串

```python
words = ["I", "love", "Python"]
text = " ".join(words)
print(text)
# I love Python
```

#### `isdigit()`

#### `isalpha()`

#### `isalnum()`

### 字串方法整理表

| 方法             | 說明       | 範例                         |
| -------------- | -------- | -------------------------- |
| `upper()`      | 轉大寫      | `"abc".upper()`            |
| `lower()`      | 轉小寫      | `"ABC".lower()`            |
| `strip()`      | 去除前後空白   | `" hi ".strip()`           |
| `lstrip()`      | 去除前空白   | `" hi ".lstrip()`           |
| `rstrip()`      | 去除後空白   | `" hi ".rstrip()`           |
| `replace()`    | 取代文字     | `"hi".replace("h", "H")`   |
| `find()`       | 找文字位置    | `"hello".find("e")`        |
| `index()`       | 找文字位置    | `"hello".index("e")`        |
| `count()`      | 計算出現次數   | `"banana".count("a")`      |
| `startswith()` | 是否以某文字開頭 | `"abc".startswith("a")`    |
| `endswith()`   | 是否以某文字結尾 | `"a.jpg".endswith(".jpg")` |
| `split()`      | 切割字串     | `"a,b".split(",")`         |
| `join()`       | 合併字串     | `",".join(["a", "b"])`     |
| `isdigit()`    | 是否為數字字串  | `"123".isdigit()`          |
| `isalpha()`    | 是否為文字    | `"abc".isalpha()`          |
| `isalnum()`    | 是否為文字或數字 | `"abc123".isalnum()`       |