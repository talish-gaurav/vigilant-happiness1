

def min(a,size):
    temp = a[0]

    for i in range(1,size):
        temp = min(temp, a[i])
    return temp


def max(a,size):
    temp = a[0]

    for i in range(1,size):
        temp = max(temp, a[i])
    return temp

a = [101,212,345,67,8901]
size = len(a)

print("Max is : ", max(a,size))
print("Min is : ", min(a, size))