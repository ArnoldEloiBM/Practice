my_list = ["Chase", "Ophelia", "Luella"]

def naive_list_search(list, target):
    for i in range(len(list)):
        if list[i] == target:
            return i
    return -1