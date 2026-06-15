#Matrix Operations Tool using Python + NumPy

This is a simple Python-based menu-driven project that performs basic matrix operations using the NumPy library. The project is built for learning purposes and helps in understanding how matrices work in Python.

##Features
This program can perform the following operations:

Addition of two matrices  
Subtraction of two matrices  
Multiplication of matrices  
Transpose of a matrix  
Determinant of a matrix (only square matrix)  

##Technologies Used

Python 3  
NumPy  
##Project Structure

Matrix-Operations-Tool/
│
├── matrix_tool.py        # Main Python file
├── requirements.txt      # Dependencies
└── README.md             # Project documentation

##How to Run
##1. Install dependencies
"pip install -r requirements.txt"

##2. Run the program
"python matrix_tool.py"

##How It Works

1. User enters two matrices (A and B)  
2. A menu is displayed with different operations  
3. User selects an operation  
4. Result is calculated and displayed on screen  

##Input Format

Enter matrix values row by row, separated by spaces.
Example:
Row 1: 1 2 3  
Row 2: 4 5 6  

##Operations Logic

Addition → A + B (same size required)  
Subtraction → A - B (same size required)  
Multiplication → np.dot(A, B)  
Transpose → A.T  
Determinant → np.linalg.det(A) (only square matrix)  

##Conditions

Matrices must have same dimensions for addition and subtraction  
For multiplication: columns of A must equal rows of B  
Determinant works only for square matrices  

##Learning Outcomes

This project helped in learning:
Basics of NumPy  
Matrix operations in Python  
Menu-driven program logic  
Input handling and validation  
