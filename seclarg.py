def print2lard(a, a_size):
    larg = seclarg = -21479898293
    for i in range(a_size):
        if (a[i] > larg):

            seclarg = larg
            larg = a[i]

        elif (a[i] > seclarg and a[i] != larg):
            seclarg = a[i]

        
    print(seclarg)

a = [1,2,3,4,5,6,7,8,9]
a_size = len(a)
print2lard(a, a_size)