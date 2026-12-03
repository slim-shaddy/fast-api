my_lists = ["Monday", "Tuesday", "Wednesday" ,"Thursday", "Friday", "Saturday", "Sunday"]
a = 0
while a < 3:
    a += 1
    for i in my_lists:
        if i == "Monday":
            print("---------------")
            print("---------------")
            continue
        print(i)