# with open("example.txt" ) as new_file:
#     contents=new_file.read()
#     print(contents)
def largest():
        with open("example.txt") as new_file:
            current=0
            for line in new_file:
                ne_line=int(line)
                if ne_line>current:
                    current = ne_line
            print(current)
                    
if __name__=="__main__":
    largest()
    