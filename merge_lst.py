# lst1=[]
# how_many_elements=int(input("enter the how many elements you want to insert in list1:"))
# for i in range(0,how_many_elements):
#     lst1.append(int(input("enter the elements:")))
#
# lst2=[]
# how_many_elements=int(input("enter the how many elements you want to insert in list2:"))
# for i in range(0,how_many_elements):
#     lst2.append(int(input("enter the elements:")))
#
# print("\n Merge list1 and list2:")
# lst=lst1+lst2
# print(lst)
#
# print("\n Merged list in descending order looks like as:")
# for i in lst:
#     lst.sort(reverse=True)
# print(lst)


# a) Write a function that merges two lists and removes duplicates while maintaining order.
lst1=[1,2,3,4]
lst2=[2,3,4,5,6]
def merged_list(lst1,lst2):
    merged=[]
    for i in lst1 + lst2 :
        if i not in merged:
            merged.append(i)
    return merged

print(merged_list(lst1,lst2))

