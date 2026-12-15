# 1.find the weather string is palindrome or not
# 2.find the larget sub string with out duplicates
# 3.find tge largest palindromic substring
# 4.find the largest comman prefic in the given array of strings



# name = input("enter the string...:")
# # i = 0
# # rev = ""
# # while i<len(name):
# #     rev = name[i]+rev
# #     i = i+1
# # print(rev)

# rev = ""
# for ch in range(len(name)-1,-1,-1):
#     rev = rev+name[ch]
# if name == rev:
#     print("palindrome")
# else:
#     print("not palindrome..")


# i = 0
# j = len(name)-1
# while i<j:
#     if name[i] != name[j]:
#         print("not palindrome")
#         break
#     j = j-1
#     i = i+1
# else:
#     print("palindrome..")

# ===================================

def check_dup(ss):
    #ss = "bana"
    lst = []
    for ch in ss:
        if ch not in lst:
            lst.append(ch)
        else:
            return True
    else:
        return False



def long_substring(string):
    i = 0
    long = ""
    while i<len(string):
        sub_string = ""
        j = i
        while j<len(string):
            sub_string = sub_string+string[j]
            verify = check_dup(sub_string)
            if not verify:
                if len(sub_string)>len(long):
                    long = sub_string
            j = j+1
        i = i+1
    return long

print(long_substring("banana"))

