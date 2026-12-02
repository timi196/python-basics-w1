# s = "Hello, World!"

# print(len(s))## 输出字符串长度
# print(s[0],s[-1])## 输出第一个和最后一个字符
# print(s[0:5])## 输出前五个字符
# print(s.lower())## 输出小写字符串
# print(s.upper())## 输出大写字符串
# print(s.replace("World","Python"))## 替换字符串中的内容
# print(s.split(","))## 按逗号分割字符串
# print("World" in s)## 判断字符串中是否包含指定内容
# print("_".join(["a","b","c"]))## 将列表中的元素用指定字符连接成字符串
# print(s[::-1])## 反转字符串


# #任务二
# name = "小明"
# score = 85.567
# print(f"{name}的成绩是{score:.1f}")## 输出成绩，保留一位小数
# print(f"{score:0f}")## 输出成绩，四舍五入为整数
# print(f"{name:>6}")## 输出姓名，右对齐，占6个字符宽度

#输入一句话
text = input("请输入一句话:").strip()
#统计字符个数
print(f"字符数的个数为：{len(text)}")
#统计单词个数
print(f"单词数：{len(text.split())}")
#反转字符串
print(f"反转字符串：{text[::-1]}")
#判断回文
normalized = text.lower().replace(" ", "")
if normalized == normalized[::-1]:
    print("是回文")
else:
    print("不是回文")
#输入 "a,b,c" 这种逗号分隔的字符串，转成列表，再用 - 拼回去
raw = input("输入逗号分隔的字符串：")   # 例如 a,b,c
parts = raw.split(",")                 # ['a', 'b', 'c']
print(parts)
print("-".join(parts))                 # a-b-c           # a-b-c
#输入一句话和一个字母，统计这个字母出现几次
text = input("请输入一句话：").strip()
letter = input("请输入一个字母：").strip()

count = text.count(letter)
print(f"该字母出现了 {count} 次")