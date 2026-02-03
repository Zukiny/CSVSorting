import csv
import time
from tkinter import Tk
from tkinter.filedialog import askopenfilename

# ===================== SORTING ALGORITHMS =====================

def bubble_sort(arr, key_func):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if key_func(arr[j]) > key_func(arr[j + 1]):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def insertion_sort(arr, key_func):
    for i in range(1, len(arr)):
        current = arr[i]
        j = i - 1
        while j >= 0 and key_func(arr[j]) > key_func(current):
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = current
    return arr


def merge_sort(arr, key_func):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid], key_func)
    right = merge_sort(arr[mid:], key_func)

    return merge(left, right, key_func)


def merge(left, right, key_func):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if key_func(left[i]) <= key_func(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

# ===================== FILE SELECTION =====================

def choose_csv_file():
    Tk().withdraw()  # Hide root window
    filename = askopenfilename(
        title="Select CSV File",
        filetypes=[("CSV files", "*.csv")]
    )
    return filename

# ===================== DATA LOADING =====================

def load_csv(filename):
    start_time = time.time()
    data = []

    with open(filename, newline='', encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["ID"] = int(row["ID"])  # ensure integer comparison
            data.append(row)

    load_time = time.time() - start_time
    return data, load_time

# ===================== MAIN PROGRAM =====================

def main():
    print("\n=== Sorting Algorithm Benchmarking Tool ===\n")

    # Select CSV file
    filename = choose_csv_file()
    if not filename:
        print("❌ No file selected.")
        return

    try:
        data, load_time = load_csv(filename)
    except Exception as e:
        print(f"❌ Error loading file: {e}")
        return

    print(f"✔ Loaded {len(data)} rows")
    print(f"✔ File load time: {load_time:.6f} seconds\n")

    # Column selection
    print("Choose column to sort by:")
    print("1. ID (Integer)")
    print("2. FirstName (String)")
    print("3. LastName (String)")
    col_choice = input("Enter choice (1-3): ")

    if col_choice == "1":
        key_func = lambda x: x["ID"]
        column_name = "ID"
    elif col_choice == "2":
        key_func = lambda x: x["FirstName"]
        column_name = "FirstName"
    elif col_choice == "3":
        key_func = lambda x: x["LastName"]
        column_name = "LastName"
    else:
        print("❌ Invalid column choice.")
        return

    # Row count
    try:
        N = int(input("\nEnter number of rows to sort (e.g. 1000, 10000, 100000): "))
    except ValueError:
        print("❌ Invalid number.")
        return

    data = data[:N]

    # Algorithm selection
    print("\nChoose sorting algorithm:")
    print("1. Bubble Sort")
    print("2. Insertion Sort")
    print("3. Merge Sort")
    algo_choice = input("Enter choice (1-3): ")

    if algo_choice == "1":
        algorithm = bubble_sort
        algo_name = "Bubble Sort"
    elif algo_choice == "2":
        algorithm = insertion_sort
        algo_name = "Insertion Sort"
    elif algo_choice == "3":
        algorithm = merge_sort
        algo_name = "Merge Sort"
    else:
        print("❌ Invalid algorithm choice.")
        return

    # Warning for inefficient algorithms
    if algo_choice in {"1", "2"} and N >= 10000:
        print("\n⚠ WARNING: This algorithm has O(n²) time complexity.")
        confirm = input("Sorting may take a long time. Continue? (y/n): ")
        if confirm.lower() != "y":
            print("❌ Sorting cancelled.")
            return

    # Sorting
    print(f"\n⏳ Sorting {N} rows by {column_name} using {algo_name}...\n")
    start_sort = time.time()

    if algo_choice == "3":
        sorted_data = algorithm(data, key_func)
    else:
        sorted_data = algorithm(data, key_func)

    sort_time = time.time() - start_sort
    total_time = load_time + sort_time

    # Output
    print("✅ First 10 sorted records:\n")
    for row in sorted_data[:10]:
        print(row)

    print("\n=== Performance Summary ===")
    print(f"File Load Time : {load_time:.6f} seconds")
    print(f"Sorting Time   : {sort_time:.6f} seconds")
    print(f"Total Time    : {total_time:.6f} seconds")

# ===================== RUN PROGRAM =====================

if __name__ == "__main__":
    main()
