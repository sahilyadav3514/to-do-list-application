tasks=[]
while True:
    c=input("add/view/del/exit:")
    if c=="add":tasks.append(input("task:"))
    elif c=="view":print(tasks)
    elif c=="del":tasks.pop(int(input("index:")))
    else:break
