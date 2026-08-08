# n = int(input("enter the year"))
# leap_year = False
#
# if n%4  ==0:
#     leap_year = True
#     if n%100 == 0:
#         leap_year = False
#         if n%400 ==0:
#             leap_year = True
#
# if leap_year:
#     print("Is leap year")
# else:
#     print("not leap year ")
# lst = []
# for i in range(1,n+1):
#     lst.append(i)
# str = [str(i) for i in lst]
# print(str)
# str3 = "".join(str)
# print(str3)
# try:
#     print(1//0)
#     print(2//"$")
#     print(3/1)
# except (ZeroDivisionError,ValueError) as e:
#     print(f"Error code: {(e)}")

s = 'aaaaaaaaaaaaaabbbbbbbcccccccc%%%%%%%%%%????????@@@@@###ffggg'
lst = []
for i in s:
    lst.append(i)
print(lst)
lst2 = {}
count=0
for i in lst:
    if i in lst2:
        lst2[i] += 1
    else:
        lst2 [i] =1
print(lst2)

