def celcius():
    try:
        C =float(input("input the celcius to convert :"))
        return  C * 9/5 + 32
    except ValueError:
        print("celcius cannot be string  TAWE")
    
if __name__== "__main__":
    print(celcius())