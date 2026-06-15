import numpy as np

def get_matrix(name):
    print(f"\nEnter Matrix {name}")

    while True:
        try:
            r = int(input("Rows: "))
            c = int(input("Columns: "))

            if r <= 0 or c <= 0:
                print("Rows and columns must be positive numbers")
                continue

            break
        except ValueError:
            print("Invalid input! Please enter numbers only.")

    print("Enter values row by row:")

    data = []

    for i in range(r):
        while True:
            try:
                row = input(f"Row {i+1}: ").strip()

                values = [float(x) for x in row.split()]

                if len(values) != c:
                    print(f"Please enter exactly {c} values")
                    continue

                data.append(values)
                break

            except ValueError:
                print("Invalid input! Use numbers only.")

    return np.array(data)


def show(mat, msg):
    print("\n" + msg)
    print(mat)


def main():

    print("=" * 40)
    print("      MATRIX OPERATIONS TOOL")
    print("=" * 40)

    A = get_matrix("A")
    B = get_matrix("B")

    while True:

        print("\nChoose Operation:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Transpose (A)")
        print("5. Determinant (A)")
        print("6. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            if A.shape == B.shape:
                show(A + B, "Result: A + B")
            else:
                print("Error: Matrices must have same dimensions")

        elif choice == "2":
            if A.shape == B.shape:
                show(A - B, "Result: A - B")
            else:
                print("Error: Matrices must have same dimensions")

        elif choice == "3":
            if A.shape[1] == B.shape[0]:
                show(np.dot(A, B), "Result: A x B")
            else:
                print("Error: Incompatible dimensions for multiplication")

        elif choice == "4":
            show(A.T, "Transpose of Matrix A")

        elif choice == "5":
            if A.shape[0] == A.shape[1]:
                det = np.linalg.det(A)
                print("\nDeterminant:", round(det, 4))
            else:
                print("Error: Determinant requires square matrix")

        elif choice == "6":
            print("Program exited successfully.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()