# for i in range(1,6):
#     print(i)
# for i in range(5):
#     print(i)
# for i in range(0,10,2):
#     print(i)
# total = 0
# for i in range(1, 101):
#     total += i
# print(f"1到100的和是:{total}")
n = 5
while n > 0:
    print(n)
    n -= 1
print("发射!")

while True:
    pwd = input("请输入密码:")
    if pwd == "123456":
        print("登陆成功")
        break
    print("密码错误，请重新输入")