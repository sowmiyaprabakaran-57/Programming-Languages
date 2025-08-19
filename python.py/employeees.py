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
        f= open("D:\\sowmiya.docs","a")
        f.write("\nempno:"+empno)
        f.write("\nempname:"+empname)
        f.write("\naddress:"+address)
        f.write("\ncity:"+city)
        f.write("\nphoneno:"+phone_no)
        f.close()
