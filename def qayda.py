#Qayda
#misal
'''def myfunction2(num):
    if num>5:
        return num
    else:
        return -num
while True:
    num=int(input())
    print(myfunction2(num))'''
#misal2
'''def function(n):
    if n==5:
        return True
    else:
        return False
while True:
    n=int(input())
    if function(n)==True:
        print(f"{n}==5")
    else:
        print(f"{n}!=5")'''
#misal3(isOdd)
'''def isOdd(n):
    if n%2==0:
        return False
    else:
        return True
while True:
    n=int(input())
    if isOdd(n)==False:
        print("cut")
    else:
        print("tek")'''
#misal4(error)
'''def error():
    print("menfi eded daxil etmisiz!!!")
while True:
   n=int(input())
   if n<0:
       error()  '''
#misal5(faktorial)
'''def faktorial(n):
    hasil=1
    for i in range(2,n+1):
        hasil*=i
    return hasil
while True:
    n=int(input())
    print(f"{n}!={faktorial(n)}")'''
#misal6  
'''def average(a,b):
    print((a+b)/2)
while True:
   a,b=map(int,input().split())
   average(a,b)
def average(a,b):
    average=(a+b)/2
    return average
while True:
  a,b=map(int,input().split())
  print(average(a,b))'''
#misal7
'''def cem(n):
    cem=0
    while n>0:
        cem+=n%10
        n//=10
    return cem
while True:
    n=int(input())
    print(cem(n))'''
#misal8(ortancili teyin eden funksiya)
'''def middle(a,b,c):
 if a>b>c or c>b>a:
     return b
 elif b>a>c or c>a>b:
     return a
 elif b>c>a or a>c>b:
     return c
while True:
    a,b,c=map(int,input().split())
    print(middle(a,b,c))'''
#qeyd
'''nece arqument oldugunu bilmirsense def(*args) yaz'''

#misal9(ededleri azalan sira ile duzsun)
'''def azalan(a,b,c):
    mini=a
    maxi=b
    for i in (a,b,c):
        if i<mini:
            mini=i
        if i>maxi:
            maxi=i
    middle=a+b+c-mini-maxi
    print(maxi,middle,mini)
while True:
 a,b,c=map(int,input().split())
 azalan(a,b,c)'''
 #misal10(ebob ekob)
'''def ebob(a,b):
    mini=a
    if b<mini:
        mini=b
    if a==0 or b==0:
        return 1
    while a%mini!=0 or b%mini!=0:
        mini-=1
    return mini
while True:
    a,b=map(int,input().split())
    print(ebob(a,b))
def ekob(a,b):
    maxi=b
    if a>b:
        maxi=a
    if a==0 or b==0:
        return 0
    while maxi%a!=0 or maxi%b!=0:
        maxi+=1
    return maxi
while True:
    a,b=map(int,input().split())
    print(ekob(a,b))'''
    
    
    

