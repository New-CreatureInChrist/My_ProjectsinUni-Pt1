list_A = [2,5446,76,42,497,5340,45650,34035,44,54045,4505045405,982,4,540]

def selectionSort(array = list):
    for i in range(len(array)):
        min = i
        for j in range(i+1,len(array)):
            if array[min] > array[j]:
                min = j
        array[min],array[i] = array[i],array[min]     

selectionSort(list_A)
print(list_A)    