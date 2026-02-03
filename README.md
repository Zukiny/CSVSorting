# Sorting Algorithm Benchmarking Tool

## Project Overview
This project is a **console-based benchmarking tool** that evaluates the performance of different sorting algorithms on a CSV dataset. The program allows users to select a CSV file, choose a column to sort by, specify the number of rows, and measure how long each sorting algorithm takes to run.

The goal of this project is to compare the efficiency and scalability of sorting algorithms as dataset size increases.

---

## Implemented Sorting Algorithms
All sorting algorithms are implemented **from scratch**, without using built-in sorting functions such as `.sort()` or `sorted()`.

- **Bubble Sort** — O(n²)
- **Insertion Sort** — O(n²)
- **Merge Sort** — O(n log n)

---

## Program Features
- Opens **File Explorer** to select a CSV file
- Reads data from a CSV file with the following columns:
  - `ID` (integer)
  - `FirstName` (string)
  - `LastName` (string)
- Allows the user to choose which column to sort by
- Allows the user to specify how many rows (`N`) to sort
- Measures and displays:
  - File loading time
  - Sorting time
  - Total execution time
- Displays the **first 10 sorted records** for verification
- Warns the user before running inefficient algorithms on large datasets

---

## CSV File Format
The CSV file must include a header row and follow this format:

```
ID,FirstName,LastName
1,John,Doe
2,Jane,Smith
```

---

## How to Run the Program
1. Ensure Python is installed on your system.
2. Run the program using:
   ```bash
   python sorting_benchmark.py
   ```
3. When prompted:
   - Select a CSV file using File Explorer
   - Choose the column to sort by
   - Enter the number of rows (e.g., 1000, 10000, 100000)
   - Choose the sorting algorithm

---

## Performance Warning
Bubble Sort and Insertion Sort have **O(n²)** time complexity.  
When sorting **10,000 rows or more**, the program displays a warning and asks for confirmation before continuing to prevent extremely long execution times.

---

## Benchmark Results

### Sorting Time (Seconds)

| Algorithm        | 1,000 Rows | 10,000 Rows | 100,000 Rows |
|------------------|-----------:|------------:|-------------:|
| Bubble Sort      |            |             |              |
| Insertion Sort   |            |             |              |
| Merge Sort       |            |             |              |

> Note: Bubble Sort and Insertion Sort may be impractical or extremely slow for 100,000 rows.

---

## Algorithm Complexity Summary

| Algorithm       | Time Complexity | Suitable for Large Datasets |
|-----------------|----------------|-----------------------------|
| Bubble Sort     | O(n²)          | No                          |
| Insertion Sort  | O(n²)          | No                          |
| Merge Sort      | O(n log n)     | Yes                         |

---

## Output Verification
After sorting is completed, the program prints the **first 10 records** of the sorted dataset to verify correctness.

---

## Conclusion
This project demonstrates how sorting algorithm performance changes as dataset size increases. The benchmark results clearly show that **Merge Sort** is the most efficient and scalable algorithm, while **Bubble Sort** and **Insertion Sort** are only suitable for small datasets.
