#activity to show change in time as the value of the variable changes
#0(n^2)
def onsquare(n):
    count=0
    for i in range(0,n):
        for j in range(0,n):
            print("*", end=" ")
            count=count+1
        print("")
    print("the number of iterations done by the code is ",count)

onsquare(5)
onsquare(4)