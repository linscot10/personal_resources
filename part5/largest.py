def largest():
    try:
        
        i =1
        num_list=[]
        while i <=3:
            num=float(input("input the number:"))
            num_list.append(num)
            i+=1
        # print(num_list)
        current=num_list[0]
        large=num_list[0]
        for j in range(len(num_list)):
            # print(j)
            current=num_list[j]
            if large <= current:
                large=current
                current=num_list[j]
                # print(current)
        print(large)
    except ValueError:
        print(ValueError)
    except TypeError:
        print(TypeError)
        
largest()