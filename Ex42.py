import random

from Ex41 import find_min_max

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
                t.append(''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ', k=5)))
            else:
                t.append(None)
        data.append(tuple(t))
    return data

def main_q4b():
    data_array = create_random_tuples(100, 3, [int, float, str])
    key_func = lambda x: x[2]
    min_tuple, max_tuple = find_min_max(data_array, key=key_func)
    print(f"min={min_tuple}")
    print(f"max={max_tuple}")



