"Randomized Quicksort vs Deterministic Quicksort"

import random
import time

def deterministic_quicksort(arr):
    """Quicksort using FIRST element as pivot"""

    if len(arr) <=1:
        return arr[:]
    pivot = arr[0]
    less = [x for x in arr[1:] if x <= pivot]
    greater = [x for x in arr[1:] if x > pivot]
    return deterministic_quicksort(less) + [pivot] + deterministic_quicksort(greater)

def randomized_quicksort(arr):
    """Quicksort using a RANDOM pivot chosen uniformly from the subarray."""
    if len(arr) <= 1:
        return arr[:]
    pivot = random.choice(arr)
    less = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]

    return randomized_quicksort(less) + equal + randomized_quicksort(greater)

def time_function(func, arr):
    """Return time in seconds that func(arr) takes."""
    start = time.perf_counter()
    _ = func(arr)
    end = time.perf_counter()
    return end - start

def generate_test_arrays(n):
    """Generate different input distributions of size n."""
    random_arr = [random.randint(0, 100000) for _ in range(n)]
    sorted_arr = sorted(random_arr)
    reverse_arr = sorted_arr[::-1]
    repeated_arr = [random.randint(0, 100) for _ in range(n)] #plethora duplicates

    return {
        "random": random_arr,
        "sorted": sorted_arr,
        "reverse": reverse_arr,
        "repeated": repeated_arr,
}

def run_experiments():
    sizes = [100, 300, 500, 1000] #adjust when too slow
    trials = 3 #average over trials

    print("size,distribution,algo,avg_time_seconds")

    for n in sizes:
        arrays = generate_test_arrays(n)
        for dist_name, arr in arrays.items():
            det_times = []
            rand_times = []
            for _ in range(trials):
                arr_copy1 = arr[:]
                arr_copy2 = arr[:]

                det_times.append(time_function(deterministic_quicksort, arr_copy1))   
                rand_times.append(time_function(randomized_quicksort, arr_copy2))
             
            avg_det = sum(det_times) / len(det_times)
            avg_rand = sum(rand_times) / len(rand_times)

            print(f"{n},{dist_name},deterministic,{avg_det:.6f}")
            print(f"{n}, {dist_name}, randomized, {avg_rand:.6f}")

if __name__ == "__main__":
    run_experiments()
