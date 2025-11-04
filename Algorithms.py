def pivot(Array:list,start:int,end:int,pivot:int) -> tuple:
    """This is the pivoting subroutine."""
    i = start
    Array[pivot],Array[start] = Array[start],Array[pivot]
    pivot = start
    for j in range(start,end+1):
        if Array[j]<Array[pivot]:
            Array[j],Array[i+1] = Array[i+1],Array[j]
            i = i+1
    Array[i],Array[pivot]=Array[pivot],Array[i]
    pivot = i
    return Array,pivot
