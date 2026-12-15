# 1.prime or not
# 2.prime numbers in between
# 3.amstrong or not
# 4.palindrome or not
# 5.lcm of two numbers
# 6.gcd of two nmbers..
# 7.perfect number
# 8.binary to decimal
# 9.decimal to binary



# num = int(input("enter the number:"))
# i = 2
# while i<num:
#     if num%i == 0:
#         print("not prime")
#         break
#     i+=1
# else:
#     print("prime")


# ===============================================


# start = int(input("enter the first number:"))
# end = int(input("enter the last numebr: "))
# while start <= end:
#     i = 2
#     while i<start:
#         if start%i == 0:
#             break
#         i = i+1
#     else:
#         print(start)
#     start +=1



#     ==========================================



# num = int(input("enter the number: "))
# new = str(num)
# res = 0
# while num>0:
#     lst = num%10
#     res = res+(lst**len(new))
#     num = num//10
# if res == int(new):
#     print("amstrong..")
# else:
#     print("not amstrong")

# ============================



# num = int(input("enter the numer:"))
# new = num
# rev = 0
# while num>0:
#     lst = num%10
#     rev = rev*10+lst
#     num = num//10
# if rev == new:
#     print("palindrome....")
# else:
#     print("not palindrome...")

#     =========================================



# num1 = int(input("enter the numebr: "))
# num2 = int(input("enter the number: "))

# i = max(num1,num2)

# while i <= (num1*num2):
#     if i%num1==0 and i%num2==0:
#         print(i)
#         break
#     i = i+1


#     ================================


# num1 = int(input("enter the number...."))
# num2 = int(input("enter the number: "))
# i = 1
# n = min(num1,num2)

# while n>=i:
#     if num1%n==0 and num2%n==0:
#         print(n)
#         break
#     n = n-1



# ===================================



# num = int(input("etner the number: "))
# count = 0
# i = 1
# while i<num:
#     if num%i == 0:
#         count = count+i
#     i = i+1
# if count == num:
#     print("perfecct number. ..")
# else:
#     print("not perfect number..")



#     ==============================================

# num = int(input("enter the numebr: "))
# binary = ""
# while num>0:
#    coe  =  num%2
#    binary = str(coe)+binary
#    num = num//2
# print(binary)


# ================================


# bin = input("enter the number...")
# num = 0

# for i in range(len(bin)):
#     if bin[i] == "1":
#         num = num+(2**(len(bin)-1-i))
# print(num)
# =====================================

