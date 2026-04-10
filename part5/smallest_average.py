def smallest_average(person1: dict, person2: dict, person3: dict):
    # print(type(person1))
    total_1=0
    value1=0
    for value in person1.values():
        if isinstance(value,int):
            
            total_1+=value
            value1+=1
    print(total_1)
    print(value1)
    
    person1_avg=total_1/value1
    
    #person 2
    total_2=0
    value_2=0
    
    for person2_value in person2.values():
        if isinstance(person2_value,int):
            total_2+=person2_value
            value_2+=1
    person2_avg=total_2/value_2
    
    #person 3
    total_3=0
    value_3 =0
    for person3_value in person3.values():
        if isinstance(person3_value,int):
            total_3+=person3_value
            value_3+=1
    
    person3_avg = total_3/value_3
    
    if person1_avg <person2_avg and person1_avg < person3_avg:
        return person1
    elif person2_avg < person1_avg and person2_avg<person3_avg:
        return person2
    else:
        return person3
            
            
            
if __name__=="__main__"  :
    
                
    person1 = {"name": "Mary", "result1": 2, "result2": 3, "result3": 3}
    person2 = {"name": "Gary", "result1": 5, "result2": 1, "result3": 8}
    person3 = {"name": "Larry", "result1": 3, "result2": 1, "result3": 1}
    # smallest_average()

    print(smallest_average(person1, person2, person3))