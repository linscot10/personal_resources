import math
def area_circle():
    try:
        r = float(input("whats the radius:"))
        if r< 0:
            raise ValueError("Radius cannot be negative")
        return math.pi *r*r
    except ValueError:
        print("error tawe")
if __name__ =="__main__": 
    print(area_circle())
    