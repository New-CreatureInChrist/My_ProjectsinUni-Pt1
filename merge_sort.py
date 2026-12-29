def mergeSort(array = list):
    length = len(array)
    if length <= 1 :
        return
    # find the middle
    middle = length // 2
    leftArr = [0] * middle
    rightArr = [0] * (length - middle)
    # left array and right array index counter , i=left, j=right.
    i = 0
    j = 0
    # for loop to add the elements of array to leftArr and rightArr respectively
    for num in range(0,length):
        if i < middle:
            leftArr[i] = array[num]
            i += 1
            
        else :
            rightArr[j] = array[num]
            j += 1
    #recursively call the whole function for left and right arrays too
    mergeSort(leftArr)
    mergeSort(rightArr)
    merge(leftArr,rightArr,array)        # merge function to sort after dividing into single elements

def merge(leftArray = list, rightArray= list, arr = list):
    leftSize = int(len(arr)/2)
    rightSize = len(arr) - leftSize
    l = 0  # left counting variable
    r = 0  # right counting variable
    i = 0  # overall tracking variable

    while l < leftSize and r < rightSize:
        if leftArray[l] < rightArray[r]:
            arr[i] = leftArray[l]
            i += 1
            l +=1
        else :
            arr[i] = rightArray[r]
            i += 1
            r += 1

    #to move the last element in left array
    while l < leftSize :
        arr[i] = leftArray[l]
        i += 1
        l += 1
    while r < rightSize :
        arr[i] = rightArray[r]
        i +=1
        r +=1    

list_elements = [2,67,453,6,890,12,1054,45,34,54]
mergeSort(list_elements)
print(list_elements)     