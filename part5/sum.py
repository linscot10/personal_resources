# sum of two numbers

def sum_of_two_numbers():
    try:
        i=1
        num_list=[]
        sum=0
        while i<=2:
            num= float(input(f"input num{i}:"))
            num_list.append(num)
            i+=1
        # print(num_list)
        for j in num_list:
            sum+=j
            # print(j)
        return sum
    except ValueError:
        print("❌ Invalid input! Please enter numeric values only.")
    
if __name__ =="__main__":      
    print(sum_of_two_numbers())