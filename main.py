contacts={}

while True:
    print("1.Add 2.View 3.Exit")
    c=input()

    if c=="1":
        name=input("Name:")
        num=input("Number:")
        contacts[name]=num
    elif c=="2":
        print(contacts)
    else:
        break
