def bubble_sort(array = list):
    for outer_c in range(len(array) - 1):
        tried = False
        for inner_c in range(len(array) - outer_c - 1):
            if array[inner_c] > array[inner_c + 1]:
                array[inner_c],array[inner_c + 1] = array[inner_c + 1],array[inner_c]
                tried = True
        if tried == False :
            break

list_elements = [23,45,765,12,5,78,905,22,7896,435]
bubble_sort(list_elements)
print(list_elements)
