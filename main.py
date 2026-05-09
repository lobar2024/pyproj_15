def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left  = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]

def merge_sort_key(arr, key=None, reverse=False):
    """Istalgan ob'ektlar ro'yxatini saralaydi."""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left  = merge_sort_key(arr[:mid],  key, reverse)
    right = merge_sort_key(arr[mid:], key, reverse)
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        a = key(left[i])  if key else left[i]
        b = key(right[j]) if key else right[j]
        if (a <= b) != reverse:
            result.append(left[i]);  i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]

if __name__ == "__main__":
    arr = [38, 27, 43, 3, 9, 82, 10]
    print("Asl    :", arr)
    print("Sorted :", merge_sort(arr))

    talabalar = [
        {"ism": "Ali",  "baho": 85},
        {"ism": "Vali", "baho": 62},
        {"ism": "Soli", "baho": 91},
    ]
    sorted_t = merge_sort_key(talabalar, key=lambda x: x["baho"], reverse=True)
    print("Reyting:", [t["ism"] for t in sorted_t])
