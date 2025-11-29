a=int(input("enter math 1st number:"));
b=int(input("enter hindi 2nd number:"));
c=int(input("enter english 3rd number:"));
d=int(input("enter science 4th number:"));
e=int(input("enter social science 5th number:"));
total=a+b+c+d+e
percent=(total/500)*100
print("total marks=",total,"percetage=",percent)
if percent>=80:
    print("you have got Grade A")
elif percent>=60:
    print("you have got grade B")
elif percent>=40:
    print("you have got grade c")
else:
    print("you have got grade d")
