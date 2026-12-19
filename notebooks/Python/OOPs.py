# class Factory:
#     a =12 # attribute

#     def hello(self): #method
#         print("How r you?")
#     print("Heloo I'm getting initialized")

# print(Factory().a)  


# Factory().hello()

# class Factory:
#     def __init__(self,material,zips,pocket):
#         self.material = material
#         self.zips = zips
#         self.pocket = pocket

# reebok = Factory("leather",3,2) 
# print(reebok.material)       

#Attribute
# class Animal:
#     name = "lion" # class attribute
    
#     def __init__(self,age):
#        self.age = age #instance attribute

#     def show(self):
#         print("how are you")

#     @classmethod
#     def hello(cls):
#         print("how are you brother")


#     @staticmethod
#     def static():
#         print("A hiow are u")

# obj = Animal(12)
                 
# class Factory:
#     a = "I am an attribute mentioned inside factory"
#     def hello(self):
#         print("heelo I am method inside factory")

#multiple inheritance
# class Animal:
#     name1 = "Lion"
# class Human:
#     name2 = "Harsh"

# class Robots(Animal,Human):
#     name3 = "Charlie123"        

# obj = Robots()
# print(obj.name2)    

# #multilevel inheritance
# class Factory:
#     def __init__(self, material, zips):
#         self.material = meterial
#         self.zips = zips

# class BhopalFactory(Factory):
#     def __init__(self, material, zips, color):
#         super().__init__(material, zips)        
#         self.color = color

# class PuneFactory(BhopalFactory):
#     def __init__(self, material, zips, color,pockets):
#         super().__init__(material, zips, color)
#         self.pockets = pockets


#lambda function
# add = lambda a : "even" if a %2 == 0 else "odd"
# print(add(24))

# a = [1,2,3,4]

# result = map(lambda x : x*2,a)

# print(list(result))

# a = [1,2,3,4,5,6,7,8,9]

# res = filter(lambda x : True if x%2 == 0 else False,a)
# print(list(res))