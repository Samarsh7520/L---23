list1 = [10,20,30,40,50]
def cube(x):
    return x*x*x

r = list(map(cube,list1))
print(r)