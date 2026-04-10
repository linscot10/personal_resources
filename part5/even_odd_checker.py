def oddEven_checker():
    try:
        
        num = int(input("input the number:"))
        
        if num % 2==0:
            print("even number")
        else:
            print("odd number")
    except ValueError:
        print("value error",ValueError)
oddEven_checker()