def list_sort(list1, list2, reverse = False):
    list1.extend(list2)

    for i in range(len(list1)):
        for j in range(len(list1) - i - 1):
            if reverse:
                if list1[j] < list1[j + 1]:
                    list1[j], list1[j + 1] = list1[j + 1], list1[j]
            else:
                if list1[j] > list1[j + 1]:
                    list1[j], list1[j + 1] = list1[j + 1], list1[j]

    return list1

print(list_sort([0,2,3], [1,5,6]))
print(list_sort([0,2,3], [1,5,6], reverse=True))
print()
print(list_sort([0,5,8], [1,6,100]))
print(list_sort([0,5,8], [1,6,100], reverse=True))
