import random
answer = random.randint(1, 100)
tries = 0


if tries <=7:
  while True:
    guess =int (input("猜个1-100的数："))
    tries += 1
    if guess > answer:
        print("大了")
    elif guess < answer:
        print("小了")
    else:
       print(f"猜对了，用了{tries}次")
       break
elif tries > 7:
    print("你已经猜了7次，游戏结束")
