

#Local vs Global Variables 


x=10
#this is a global variable
def func(): 
    x=15  #this is a local variable
    print(x)
func()  #prints local variable
print(x)  #prints global variable


################################################################


#After changing the local variable as global
x=10
def func():
    global x  #declaring x as global variable
    x=15  #this is a global variable now
    print(x)
func()
print(x)  #prints global variable