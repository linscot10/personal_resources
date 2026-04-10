def count_vowels(s:str):
    vowels = set("aeiou")
    # s=input("string:")
    s_lower=s.lower()
    count=0
    for ch in s_lower:
        if ch in vowels:
            count+=1
    return count
if __name__=="__main__":
     examples = ["hello", "AEIOU", "Lawrence", "bcdfg", ""]
     for lst in examples:
        #  print(lst)
         print(f"{lst} --> {count_vowels(lst)}")