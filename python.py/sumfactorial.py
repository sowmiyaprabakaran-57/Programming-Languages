import sumoffactorial
x=int(input("Enter the value"))
t=0
i=1
while(i<=x):
    t=t+sumoffactorial.sum_fact(i)
    i=i+1
print("result",t)
