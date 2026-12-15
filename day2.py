
# 1.remove duplicates
# 2.second max
# 3.k-n iterations....





# def remove_duplicates(lst):
#     new = []
#     dit = {}
#     for i in range(len(lst)):
#         if lst[i] in dit:
#             dit[lst[i]] +=1
#         else:
#             dit[lst[i]] = 1
#             new.append(lst[i])
#     return new
# print(remove_duplicates([1,2,1,4,3,4,3]))

# ========================

# def second_max(lst):
#     max = float('-inf')
#     second_max = float('-inf')
#     for i in lst:
#         if i>max:
#             second_max = max
#             max = i
#         elif i>second_max:
#             second_max = i
#     return max,second_max
# print(second_max([5, 2, 8, 1, 4]))

# =====================================


# lst = [1,2,3,4,5]
# k = 2
# i = 0
# while i<k:
#     last = lst[len(lst)-1]
#     j = len(lst)-1
#     while j>0:
#         lst[j] = lst[j-1]
#         j= j-1
#         lst[0] = last
#     i = i+1
# print(lst)



# lst = [1,2,3,4,5]
# k = 2
# for i in range(k):
#     new = lst.pop()
#     lst.insert(0,new)
# print(lst)

# ===================================

