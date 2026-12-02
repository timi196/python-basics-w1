students = [
    {"name": "张三", "scores": [90, 85, 78]},
    {"name": "李四", "scores": [66, 72, 58]},
    {"name": "王五", "scores": [88, 91, 95]},
]

while True:
    print("\n===== 成绩管理 =====")
    print("1. 查看全部")
    print("2. 统计")
    print("3. 按姓名查询")
    print("4. 录入新学生")
    print("0. 退出")
    choice = input("请选择：").strip()

    if choice == "1":
        for s in students:
            avg = sum(s["scores"]) / len(s["scores"])
            print(f'{s["name"]}：{s["scores"]}，平均 {avg:.1f}')
    elif choice == "2":
        all_scores =[]
        for s in students:
            all_scores += s["scores"]

        total = len(all_scores)
        print(f"人数:{len(students)}")
        print(f"全体平均成绩:{sum(all_scores)/total:1f}")
        print(f"最高分:{max(all_scores)}，最低分:{min(all_scores)}")
        pass_count = 0
        for x in all_scores:
            if x >= 60:
                pass_count += 1
        print(f"及格率：{pass_count / total * 100:.0f}%")
    elif choice == "3":
        name =input("请输入学生姓名：").strip()
        found = False
        for s in students:
            if s["name"] == name:
                avg = sum(s["scores"]) / len(s["scores"])
                print(f'{s["name"]}：{s["scores"]}，平均 {avg:.1f}')
                print(f"{name}的成绩为：{s['scores']}")
                found = True
                break
        else:
                    print(f"未找到学生 {name}")
    elif choice == "4":
        name = input("请输入学生姓名:").strip()
        raw  = input("请输入学生成绩(用逗号分隔):").strip()
        parts = raw.split(",")
        scores = []
        for p in parts:
            p=p.strip()
            if p.isdigit():
                scores.append(int(p))
        if not scores:
            print("没有有效成绩，未添加学生")
        else:
            students.append({"name": name, "scores": scores})
            print(f"已添加学生 {name}，成绩为 {scores}")

    elif choice == "0":
        print("再见")
        break
    else:
        print("输入无效，请输入 0-4")