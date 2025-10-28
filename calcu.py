
class calculation :
    def add(self,a,b):
        sum=a+b
        return sum
    def diff(self,a,b):
        diff=a-b
        return diff
    def mult(self,a,b):
        mult=a*b
        return mult
    def div(self,a,b):
        if b!=0:
            div=a/b
            return div
        else:
            return 'invalid'

calc=calculation()
print('enter + for add')
print('enter - for diff')
print('enter * for mul')
print('enter / for division')
print('enter c for exit')
print('enter the option:')

a=int(input('enter the a value :'))
 
while True:
    oper = input('enter the operator :')
    b = int(input('enter the b value'))
    if oper == 'c':
        break
    if oper == '+':
        a=calc.add(a,b)
        print(a)
    elif oper == '-':
        a=calc.diff(a,b)
        print(a)
    elif oper == '*':
        a = calc.mult(a,b)
    elif oper == '/':
        a = calc.div(a,b)
        print(a)
    else:
        print('invalid operator')
    







