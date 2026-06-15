"""
---------------------------------------------------------
            Matrix Multiplication Program
---------------------------------------------------------
Description:
    This program performs matrix multiplication by taking
    matrix dimensions and matrix elements as user input.

Author: Your Name
Language: Python 3.x
---------------------------------------------------------
"""

def get_matrix(rows, cols, matrix_name):
    """
    Reads matrix elements from the user.

    Args:
        rows (int): Number of rows.
        cols (int): Number of columns.
        matrix_name (str): Name of the matrix.

    Returns:
        list: 2D list representing the matrix.
    """
    print(f"\nEnter elements for {matrix_name} ({rows}x{cols}):")
    matrix = []

    for i in range(rows):
        row = []
        for j in range(cols):
            value = int(input(f"Enter element [{i + 1}][{j + 1}]: "))
            row.append(value)
        matrix.append(row)

    return matrix


def multiply_matrices(matrix_a, matrix_b):
    """
    Multiplies two matrices.

    Args:
        matrix_a (list): First matrix.
        matrix_b (list): Second matrix.

    Returns:
        list: Resultant matrix after multiplication.
    """
    rows_a = len(matrix_a)
    cols_a = len(matrix_a[0])
    cols_b = len(matrix_b[0])

    # Initialize result matrix with zeros
    result = [[0 for _ in range(cols_b)] for _ in range(rows_a)]

    # Matrix multiplication logic
    for i in range(rows_a):
        for j in range(cols_b):
            for k in range(cols_a):
                result[i][j] += matrix_a[i][k] * matrix_b[k][j]

    return result


def display_matrix(matrix, title):
    """
    Displays a matrix in formatted style.
    """
    print(f"\n{title}")
    for row in matrix:
        print(" ".join(f"{value:5}" for value in row))


def main():
    """
    Main function to execute the matrix multiplication program.
    """
    print("=" * 55)
    print("        MATRIX MULTIPLICATION PROGRAM")
    print("=" * 55)

    # Input dimensions for Matrix A
    rows_a = int(input("\nEnter number of rows for Matrix A: "))
    cols_a = int(input("Enter number of columns for Matrix A: "))

    # Input dimensions for Matrix B
    rows_b = int(input("\nEnter number of rows for Matrix B: "))
    cols_b = int(input("Enter number of columns for Matrix B: "))

    # Validate dimensions
    if cols_a != rows_b:
        print(
            "\nError: Matrix multiplication is not possible.\n"
            "The number of columns in Matrix A must be equal "
            "to the number of rows in Matrix B."
        )
        return

    # Get matrix values
    matrix_a = get_matrix(rows_a, cols_a, "Matrix A")
    matrix_b = get_matrix(rows_b, cols_b, "Matrix B")

    # Multiply matrices
    result_matrix = multiply_matrices(matrix_a, matrix_b)

    # Display output
    display_matrix(matrix_a, "Matrix A:")
    display_matrix(matrix_b, "Matrix B:")
    display_matrix(result_matrix, "Result (A × B):")

    print("\nMatrix multiplication completed successfully.")


# Entry point of the program
if __name__ == "__main__":
    main()