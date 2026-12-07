# # scores = [85,92,60]
# # print(scores[0])  # 输出第一个元素
# # print(scores[-1])  # 输出最后一个元素
# # print(len(scores))  # 输出列表的长度

# # scores.append(77)  # 在列表末尾添加一个元素
# # scores[0] = 90
# # print(scores)  # 输出修改后的列

# # print(sum(scores))  # 输出列表中所有元素的和
# # print(max(scores))  # 输出列表中的最大值
# # print(min(scores))  # 输出列表中的最小值

# # for s in scores:
# #     print(s)

# # print(scores[1:3])      # 下标 1、2，不含 3
# # print(scores[:2])       # 前两个
# grades = {"小明": 85, "小红": 92}

# print(grades["小明"])       # 85
# grades["小刚"] = 60         # 新增
# print(grades)

# for name, score in grades.items():
#     print(name, score)

# print(grades.get("小李", 0))  # 不存在时返回默认值 0，不报错




#错误示范：
# scores = []
# for i in range(5):
#     score = int (input("请输入学生成绩:"))
#     scores.append(score)
# print("学生成绩平均分为:", sum(scores)/len(scores))
# print("学生成绩最高分为:",max(scores))
# print("学生成绩最低分为:",min(scores))

# dict = {"小明": 85, "小红": 92, "小刚": 60}
# for name,score in dict.items():
#     print(name,score)

# name = input("请输入学生姓名:")
# if name in dict:
#     print(name,"的成绩为:",dict[name])
# else:
#     print("查无此人")

#输入5个成绩，算平均分，最高分，最低分
scores = []
for i in range(5):
    score = int(input(f"请输入第{i+1}个学生成绩:"))
    scores.append(score)
print(f"平均分:{sum(scores)/len(scores)}")
print(f"最高分:{max(scores)}")
print(f"最低分:{min(scores)}")
#3人成绩字典，遍历打印
grades = {"小明": 85, "小红": 92, "小刚": 60}
for name, score in grades.items():
    print(name, score)
#输入姓名查成绩，差不到提示
name = input("请输入要查询的学生姓名:")
if name in grades:
    print(f"{name}的成绩为:{grades[name]}")
else:
    print("查无此人")