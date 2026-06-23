print("Hello World!")
print(2+3)
x = 10
y = 5
print(x)

x = 5
for i in range(10):
    print(i)
list = [4, 5, 6, 8, 9]
for i in range(len(list), 1, -1):
    list[i] = list[i-1]
    print(list)


def remove(list, value):
    for i in range(len(list)):
        if list[i] == value:
            for j in range(i, len(list)-1):
                list[j] = list[j+1]
            list.pop()  # remove last duplicate
            return
