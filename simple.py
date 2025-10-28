'''def isodd(a):
    if a % 2 ==1:
        print(a ,"is odd")
arr = input().split()
for i in arr:
    a = int(i)
    isodd(a)




def isprime(a):
    i=1
    count=0
    while i<=a:
        if a%i==0:
            count+=1
        i += 1
    if count == 2:
       return a
    
a = input().split()
for i in a:
    a = int(i)
    res = isprime(a)
    if res:
        print(res)



def iseven(num):
    if num%2==0:
        return num

def reverse(num):
    rev = num[::-1]
    return num

arr = input().split()
for i in arr:
    a = int(i)
    res = iseven(a)
    result = reverse(str(res))
    if result:
        print(result)
'''



from Oops import A,B

obj = A()
obj.aa()


obj1 = B
obj.aa()










































    
