class myClass:
    __privateVar = 27
    
    def __privmeth(self):
        print("I am inside a class My Class")

    def hello(self):
        print("Private variable value",myClass.__privateVar)
    
foo = myClass()
print(foo.hello())
print(foo.__privateVar)

    