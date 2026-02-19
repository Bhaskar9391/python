'''#multi level inheritance
class parent:
    def details(self):
        print('parent details')

    def age(self):
        print('age = 10')
        
class child1(parent):
    def child1_details(self):
        print('child1 details')
    def child1_age(self):
        print('child1 age = 20')
        
class grand_child(child1):
    def grand_child_details(self):
        print('grand chlid details')

obj = grand_child()
obj.child1_details()
obj.details()
obj.grand_child_details()

#multiple level inheritance
class parent:
    def details(self):
        print('parent details')

    def age(self):
        print('age = 10')
        
class child1(parent):
    def child1_details(self):
        print('child1 details')
    def child1_age(self):
        print('child1 age = 20')
        
class child2(parent):
    def child2_details(self):
        print('chlid2 details')

obj = child2()
obj2 = child1()
obj.child2_details()
obj.details()
obj2.child1_age()
obj2.age()

# heirerchical

class father:
    def F_details(self):
        print('Father details')

class mother:
    def M_details(self):
        print('mother details')
        
class child(father,mother):
    def c_details(self):
        print('child details')

obj = child()
obj.c_details()
obj.F_details()
obj.M_details()
        
        
 
# polymorphism   -->it act as many form


class vehicles:
    def mode(self):
        pass

class bus(vehicles):
    def mode(self):
        print("road")

class plane(vehicles):
    def mode(self):
        print("air")

class boat(vehicles):
    def mode(self):
        print("water")

obj =boat()
obj.mode()
obj =plane()
obj.mode()
obj =bus()
obj.mode()     # the mode act as manu forms 



#over loading   ---> compile time polymophoism   --->python donot support the overloading
                                                     
def add(a,b):
    print(a+b)

def add(a,b):
    print("sum =", a+b)

add(20,30)    #sum =50
 # it work the last add because it overcome the values by last values
 # the function is update by the function 2
 
python donot support the overloading

to use overloading we use the multimethod by using @multimethod

           
def add(a,b):
    print(a+b)

def add(a):
    print("sum =", a+b)

add(20,30)     # positional argument error  to overcome the error

from multimethod import multimethod
#decorator
@multimethod
def add(a:int,b:int):
    print(a+b)
    
@multimethod
def add(a:int):
    print("sum =", a)

add(20,30)    


from multipledispatch import dispatch
#decorator 
@dispatch(int,int)
def add(a,b):
    print(a+b)
    
@dispatch(int)
def add(a):
    print("sum =", a)

add(20,30)    


class oper:
    @multimethod
    def add(self,a:int,b:int,c:int):
        print(a+b+c)

    @multimethod
    def add(self,a:int,b:int):
        print(a+b)
    
    @multimethod
    def add(self,a:int):
        print("sum =", a)

    @multimethod
    def add(self,a:str):
        print('empty')
obj =oper()
obj.add(30)       #30
obj.add(30,20)    #50
obj.add('30')     # empty
obj.add(30,20,10) # 60                



class A:
    def aa(self):
        self.name = "ramu"
        print(self.name)



class B:
    def aa(self):
        self.name = "ramu"
        print(self.name)





from abc import ABC,abstractmethod
class Syllabus(ABC):
    @abstractmethod
    def sub_1(self):
        pass
    @abstractmethod
    def sub_2(self):
        pass
    @abstractmethod
    def sub_3(self):
        pass
    @abstractmethod
    def sub_4(self):
        pass

class 
syllabus = Syllabus()'''



#

# n = int(input())
# fact = 1
# i = 1
# while i<=n:
#     fact *= i
#     i += 1
# print(fact)


# def total(*numbers):
#     print(sum(numbers))

# total(1,2,3,4,8)

# def details(**info):
#     print(info)

# details(name="bhaskar",age=24,Email="butra@gmail.com",f_name="Lakshmi Narayana")

# square = lambda x: x * x
# print(square(6))

# numbers = [1, 2, 3, 4, 5, 6]

# even = list(filter(lambda x: x % 2 == 0, numbers))
# print(even)

# students = [("Bhaskar", 55), ("Amit", 90), ("Neha", 78)]

# sorted_list = sorted(students, key=lambda x: x[1])
# print(sorted_list)

try:
    x = 10 / 0

except ZeroDivisionError:
    print("Error occurred")
else:
    print("Result:", x)
finally:
    print("Execution completed")







































    
