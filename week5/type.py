Fullname = "Keartthisak Huabphra"
StudentID = 684245003
Gpax = 3.52
Age = 19
#print(type(x))
#print(type(y))
#print(type(z))

def checkType(data):
    #print(Type(data))
    return type(data)
    
#data = checkType(x)
if type(Fullname) == str:
    print("is String", Fullname)
else:
    print("is not String", Fullname)
if type(StudentID) == complex:
    print("is complex", StudentID)    
else:
    print("is not complex",StudentID)
if type(Gpax) == float:
    print("is float", Gpax)
else:
    print("is not float", Gpax)
if type(Age) == int:
    print("is integer",Age)
else:
    print("is not integer",Age)    
    