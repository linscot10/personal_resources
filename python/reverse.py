def string_reverse(str):
    if len(str)==0:
        return str
    else:
        return string_reverse(str[1:]) + str[0]
str = ""

reverse=string_reverse(str)
print(reverse)

def summation(n):
    if n == 1:
        return 0
    return n + summation(n-1)
a= summation(5)
print(a)