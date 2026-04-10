def palindrome_checker():
    s=input("enter string to check for palindrome:")
    s_lower=s.lower()
    print(s_lower)
    palindrome=s_lower[::-1]
    print(palindrome)
    if s_lower==palindrome:
        print(True)
    else:
        print(False)

palindrome_checker()