def count_words():
    words=["kirauni","hello","watu","wangu wueeh"]
    
    for word in words:
        count=0
        # print(word)
        for ch in word:
            # print(ch)
            count+=1
        print(f"{word}-->{count}")
            
if __name__=="__main__":
    count_words()