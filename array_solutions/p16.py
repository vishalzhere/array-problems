#check if two arrays are equal

def checkEqual(a, b) -> bool:
        a.sort()
        b.sort()
        if a ==b :
            return True
            
        else:
            return False
        

a = [1,2,3,4,5,6,7]
b = [2,3,4,1,5,6,7]
print(checkEqual(a,b))