#输入两个数，输出他们的和
a=float(input("请输入第一个数:"))
b=float(input("请输入第二个数:"))
sum = a+b
print(f"两个数的和是:{sum}")


#输入一个整数，判断它是奇数还是偶数
n = int (input ("请输入一个整数:"))
if n%2 == 0:
    print(f"{n}是偶数")
else:
    print(f"{n}是奇数")

#输入年龄，大于等于18输出“成年”，否则输出“未成年”
age = int(input("请输入年龄:"))
if age>=18:
    print("成年")
else:
    print("未成年")    