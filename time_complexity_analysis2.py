#activity to show change in time as the value of the variable changes

#0(n)Time
def showtime(n):
    count=0
    for i in range(1,n+1):
        count=count+1
    print("the number of iterations done by the code is ",count)

showtime(5)
showtime(10)