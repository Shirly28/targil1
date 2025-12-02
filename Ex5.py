import random
import string

def create_random_tuples(count, size, types):
    data = []
    for _ in range(count):
        t = []
        for type_ in types:
            if type_ is int:
                t.append(random.randint(1, 1000))
            elif type_ is float:
                t.append(random.uniform(1.0, 1000.0))
            elif type_ is str:
                t.append(''.join(random.choices(string.ascii_letters, k=5)))
        data.append(tuple(t))
    return data

def insertion_sort(a, key=lambda x: x):
    n = len(a)
    for i in range(1, n):
        current_item = a[i]
        current_key = key(current_item)
        j = i - 1
        while j >= 0 and current_key < key(a[j]):
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = current_item
    return a

def main_q5():
    key_int = lambda x: x[0]
    key_float = lambda x: x[1]
    key_str = lambda x: x[2]
    
    list1 = create_random_tuples(10, 3, [int, float, str])
    print("--- Sorted by int ---")
    print("Original start:", list1[:3], "...")
    insertion_sort(list1, key=key_int)
    print("Sorted start:", list1[:3])
    print("Sorted end:", list1[-3:])
    print("-" * 30)
    
    list2 = create_random_tuples(10, 3, [int, float, str])
    print("--- Sorted by float ---")
    print("Original start:", list2[:3], "...")
    insertion_sort(list2, key=key_float)
    print("Sorted start:", list2[:3])
    print("Sorted end:", list2[-3:])
    print("-" * 30)

    list3 = create_random_tuples(10, 3, [int, float, str])
    print("--- Sorted by str ---")
    print("Original start:", list3[:3], "...")
    insertion_sort(list3, key=key_str)
    print("Sorted start:", list3[:3])
    print("Sorted end:", list3[-3:])
    print("-" * 30)

main_q5()
