import numpy as np
import random

#Task1

def AddRightDigit(D, K):
    """
    Add digit D to the right of positive integer K.
    Example: K = 12, D = 7 -> 127
    D - integer digit 0....9
    K - positive integer
    """
    if not (0 <= D <= 9):
        raise ValueError("D must be in range 0....9")
    return K * 10 +D


def Task1_process_list(K, D1, D2):
    """
    Accept initial number K and two digits D1, D2.
    Return results of two sequential right-digit additions.
    """
    r1 = AddRightDigit(D1, K)
    r2 = AddRightDigit(D2, r1)
    return r1, r2


def Task1():
    """
    Input-output function for the whole task 1.:
    """
    print("--->   TASK 1  <----")
    K = int(input("Enter the positive integer K: "))
    D1 = int(input("Enter digit D1 (0-9): "))
    D2 = int(input("Enter digit D2 (0-9): "))

    r1, r2 = Task1_process_list(K, D1, D2)

    print("After adding D1:", r1)
    print("After adding D2:", r2)

#Task2

def Matrix_calculate(filename):
    """
    Reads matrix from file, computes:
    1) Sum and product for each column
    2) Sum of matrix with random matrix of same size

    Returns tuple:
    (col_sums, col_products, new_matrix)
    """

    #load matrix from file
    matrix = np.loadtxt(filename)
    rows, cols = matrix.shape

    #1)
    col_sums = np.sum(matrix, axis=0)
    col_products = np.sum(matrix, axis=0)

    #2)
    random_matrix = np.random.randint(1, 10, size=(rows, cols))
    sum_matrix = matrix + random_matrix

    return col_sums, col_products, sum_matrix


def Matrix():
    """
     Outer function — no parameters.
    Asks file name and shows results.
    """
    print("--->   TASK 2  <----")
    filename = input("Enter file name (filename): ")

    col_sums, col_products, sum_matrix = Matrix_calculate(filename)

    print("\nColumn sums:", col_sums)
    print("Column products:", col_products)
    print("\nMatrix after adding random matrix:")
    print(sum_matrix)