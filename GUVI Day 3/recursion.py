#def get_data(*data):
    # print(data)
# get_data(1,3,6,5,2)

# def profile(name,age):
#     print("My name is ",name,"and my age is ",age)
# profile(age=18,name="Kaushik")
# def profile(name,age=18):
#     print("My name is",name,"and my age is ",age)
# profile("Kaushik")

# def fact(n):
#     if n == 0:
#         return 1
#     else:
#         return n * fact(n-1)
# print(fact(5))
# print(fact(50))
# print(fact(0))

lst=[1,2,3,4,5]
mul_by_5=list(map(lambda x:x*5,lst))
print(mul_by_5)

odds=list(filter(lambda x:x%2==1,lst))
print(odds)