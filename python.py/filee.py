i=1
while(i<=1):
    status=int(input("Do you want to exit, Press Key 3"))
    if(status==3):
        break
    else:
        empno=input("empno")
        empname=input("empname")
        address=input("address")
        city=input("city")
        phone_no=input("phoneno")
        file.write(empno,empname,address,city,phone_no)
