# Sorting Algorithms Comparison

This project benchmarks and compares the performance of various sorting algorithms implemented in Python.  
It measures the execution time of each algorithm on a randomly generated dataset of integers.

## Implemented Algorithms
The project includes the following sorting algorithms:
- **Bubble Sort**
- **Insertion Sort**
- **Selection Sort**
- **Merge Sort**
- **Quick Sort**

Each algorithm is implemented in a separate Python module.

## Project Structure
```
├── bubble_sort.py
├── insertion_sort.py
├── selection_sort.py
├── merge_sort.py
├── quick_sort.py
├── compare.py
└── README.md
```

- `compare.py` → Runs all sorting algorithms on the same dataset and measures their execution times.
- Each `*_sort.py` → Contains the implementation of a specific sorting algorithm.

## Usage
1. Clone the repository

2. Run the benchmark:
   ```bash
   python compare.py
   ```

3. Example output:
   ```
   Bubble Sort    : 4.532821 s
   Insertion Sort : 2.121394 s
   Quick Sort     : 0.003214 s
   Merge Sort     : 0.004578 s
   Selection Sort : 1.987321 s
   ```

## Notes
- The garbage collector is temporarily disabled during benchmarking to improve measurement consistency.