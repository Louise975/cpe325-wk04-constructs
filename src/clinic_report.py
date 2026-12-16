import time, atexit 
_t0 = time.perf_counter()
atexit.register(lambda: print(f"\nRuntime: {time.perf_counter() - _t0:.6f}s"))

def total_patients(days):
    total = 0
    for n in days:
        total += n
    return total

def average_patients(days):
    a = total_patients(days)
    ave = a / len(days)
    return ave

def zero_days(days):
    count = 0
    for n in days:
        if n == 0:
            count += 1
    return count



if __name__ == "__main__":
    sample = [12, 15, 0, 14, 18, 0, 16]
    print("input:", sample)
    print("total:", total_patients(sample))
    print("average:", average_patients(sample))
    print("zero days:", zero_days(sample))