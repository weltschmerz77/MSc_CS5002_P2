#!/usr/bin/env python3
import sys
# import the logging module i wrote to log all information in a log file
from log_helper import simple_log

# Initialize the log so i can log information below
log = simple_log('log_book.txt')

# This is the modularized code to make a table, both add_table.py and mult_table.py will call upon mk_table function to make different tables
def mk_header(n,symbol,column_width):
    '''Generate a dynamic header for the table'''
    return f"{symbol:>{column_width}}" + ''.join(f"{i:>{column_width}}" for i in range(-n, n + 1)) + '\n'

def mk_separator(n,symbol,column_width):
    '''Generate header for tables'''
    # Because separator is calculated by the length of the header, where the symbol is supposed to take up an space equavalent to column width
    # but because one operation symbol is not as big as numbers with a minus symbol, we need this extra padding to account for that.
    extra_padding = 1
    return f'{"-" * (len(mk_header(n,symbol,column_width))+ extra_padding)}\n'

def mk_rows(n,symbol,column_width):
    '''Generate rows dynamically based on the number input '''
    rows = []
    for i in range(-n, n + 1):
        # make the first part of the rows
        row = f"{i:>{column_width}}"
        for j in range(-n, n + 1):
            # Using an if loop to flexibily change the operation
            result = (Pseudonumber(i) + Pseudonumber(j)).object if symbol == '+' else (Pseudonumber(i) * Pseudonumber(j)).object
            row += f"{result:>{column_width}}"
        # append the rest of the part to the list of rows
        rows.append(row + '\n')
    return rows
    
def mk_table (n,symbol,column_width):
    '''Print out a formatted table showing -n to n of the pseudonumber calculation result '''
    try:
        # call the check_type function, if the function caught an error, return an empty string to exit the function to avoid further error and also to avoid a 'None' being outputted.
        if not check_type(n, allowed_type=int, other=symbol, context='check_int'):
            return ''
        # To take the absolute value of n so if -n is inputted it won't cause an error
        n = abs(n)
        separator = mk_separator(n, symbol,column_width)
        header = mk_header(n, symbol,column_width)
        row = ''.join(mk_rows(n,symbol,column_width))

        # Add all the parts of the table together
        table = separator + header + separator + row + separator
        log.info('Addition table printed successfully')
        return table

    except Exception as e:
        log.error(f"Unexpected error while printing the addition table: {e}")
        raise

# A reusable execute function to set the logic for both add and mult table, used if __name__ == "__main__"
def execute(usage_message):
    if len(sys.argv) != 3:
        print(usage_message)
        # exit(1) to exit the system, using 1 to show the system that an error happened
        sys.exit(1)
    else:
        try:
            # Define all the function arguments from the system arguments recieved
            n = int(sys.argv[1])
            symbol = str(sys.argv[2])
            column_width = len(str(n)) + 2
            print(mk_table(n,symbol,column_width))
        except ValueError:
            print('n needs to be of integer type.')
            sys.exit(1)
        except Exception as e:
            print (f'Unexpected error occured: {e}')
            sys.exit(1)

# /* Some of the code below was taken from example source code from coursework specification and modified to fit more functionality */
# /* BEGIN Modified Code */
class Pseudonumber:
    ''' This class contains pseudonumbers created by different man-made mathmatical operations '''
    
    def __init__(self, obj):
        try:
            # Call the check_type function to check types
            check_type(obj,allowed_type=(Pseudonumber,int),context = 'check_int')
            # store the underlying integer
            self.object = obj
        except Exception as e:
            log.error(f'Unexpected error occured during object initialization: {e}')
            raise
        
    def __repr__(self):
    # enclose the integer in <...> to distinguish it from usual integers
        representation = f'< {str(self.object)} >'
        log.info(f'__repr__ was called, current representation:{representation}')
        return representation

    
    def __getitem__(self,index):
        '''This method allows me to access matrices via indexing '''
        return self.matrix[index]
    
    def __add__(self,other):
        '''This method define '+' implementing x+y = min(x,y) rule'''
        try:
            check_type([[other]],allowed_type = (Pseudonumber,int),operation = 'Addition')
            # following the rules from the specification and take the minimal value from two numbers
            result = Pseudonumber(min(self.object, other.object))
            log.info(f'{self} + {other}, result: {result}')
            return result
        except Exception as e:
            log.error(f'Unexpected error occured during add : {e}')
            raise
# /* END Modified Code */
    
    def __mul__(self,other):
        '''This method define multiplication '*' as x * y = x + y'''
        try:
            # Similar process as __add__
            check_type([[other]],allowed_type = (Pseudonumber,int),operation = 'Multiplication')
            result = Pseudonumber(self.object + other.object)
            log.info(f'{self} * {other}, result : {result}')
            return result
        except Exception as e:
            log.error(f'Unexpected error occured during add: {e}')
            raise

# Use a 'All-in-One' type checker for both pseudonumber and pseudomatrix classes
def check_type(input_value, allowed_type=(Pseudonumber,int), operation=None, other=None,context = 'matrix'):
    '''
    Validates the input for both single values and matrixes. This is to ensure type compatibility and square metrixs

    Arguments: 
    - matrix: This is the inputted list, it needs to be 2D
    - allowed_types: this is all the types allowed in order to perform the operation successfullt
    - operation: the operation that is being performed for different function
    - other: An optional second matrix to be validated 
    - context: to allow type check for matrix and single integer

    Error Handling:
    - ValueError: If the Matrix is not a 2D list or if the matrix is not a square matrix
    - TypeError: If elements are not of the allowed types or if 'other' is incompatible
    '''
    try:
        if context == 'matrix':
            # Check if the matrix is 2D
            if not isinstance(input_value,list) or not all(isinstance(row, list) for row in input_value):
                log.error(f'Input must be a 2D list, {type(input_value)} was recieved instead')
                raise ValueError('Input must be a 2D list')
        
            # Check if the matrix is a square matrix
            if not all(len(row) == len(input_value) for row in input_value):
                log.error('Matrix must be square')
                raise ValueError('Matrix must be square')
        
            # Check if each item of each row of the matrix is of the allowed type (Pseudonumber, int)
            for row in input_value:
                for item in row:
                    if not isinstance(item,allowed_type):
                        log.error(f'Error occured during {operation}, operand must be pseudonumber instance, {type(item)}was recieved instead')
                        raise TypeError('All elements of the matrix must be pseudonumber')
                        
            # If there is another matrix being inputted, check for the compatibility with matrix regarding type and size
            if other is not None:
                if not isinstance(other, Pseudomatrix) or len(input_value) != len(other.matrix):
                    log.error("Both matrices must be square and of the same dimension for multiplication")
                    raise ValueError("Both matrices must be square and of the same dimension for multiplication")

        # use the context to seperate the checks, so for integer number and matrices the type_checker is different based on context
        elif context == 'check_int':
            # check if 'n' is an integer
            if not isinstance(input_value,int):
                log.error(f'"n" must be an integer, but received {type(input_value)}')
                raise TypeError('"n" must be an integer')
    
            # check if the symbol is in allowed types
            if other is not None and other not in ['+','*']:
                log.error(f"Unsupported operation symbol: '{other}'. Allowed symbols are '+' and '*'")
                raise ValueError(f"Unsupported operation symbol: '{other}'. Only '+' and '*' are allowed.")
                
    except (ValueError, TypeError) as e:
        print(f'Validation error occured:{e}')
        log.error(f'Validation error occured:{e}')
        return False
    return True
                
    
class Pseudomatrix:
    '''This class represents a bunch of square pseudomatrix'''
    
    # Initialize the matrix
    def __init__ (self,matrix):
        try:
            # Checking the type by calling check_type functions
            check_type(matrix,allowed_type = Pseudonumber)
            self.matrix = matrix
            self.size = len(matrix)
            log.info(f'Pseudomatrix initialized with size {self.size}x{self.size}')

        except Exception as e:
            log.error(f'Error during pseudomatrix initialization: {e}')
            raise

    def __repr__(self):
        '''This method overwrite the printing statement to represent the pseudomatrix in the desired way '''
        rows = [f"[{', '.join(repr(item) for item in row)}]" for row in self.matrix]
        representation = f"<[{', '.join(rows)}]>"
        log.info(f'Pseudomatrix representation generated: {representation}')
        return representation
            
    def __add__(self, other):
        '''Adds two Pseudomatrix instances element-wise'''
        check_type(self.matrix,allowed_type = Pseudonumber,other = other) 
        # Perform element-wise addition using the Pseudonumber addition rule (min)
        result = [
            [self.matrix[i][j] + other.matrix[i][j] for j in range(self.size)]
            for i in range(self.size)
        ]
        return Pseudomatrix(result)
    
    def __mul__(self,other):
        '''Multiplies two pseudomatrix using custome pseudonumber rules '''
        check_type(self.matrix,allowed_type = Pseudonumber,other = other)
        # initialize an empty result matrix
        result = [[Pseudonumber(0) for _ in range(self.size)] for _ in range(self.size)]
        # access items in self and other matrices
        for i in range(self.size):
            for j in range(self.size):
                # assign the product to None first instead of 0 as starting point, so when two numbers add each other, it wouldn't take the minimal out of two which will make the output constantly 0.
                product = None
                for k in range(self.size):
                    # Multiply elements (using Pseudonumber's custom __mul__)
                    term = self.matrix[i][k] * other.matrix[k][j]
                # If product is None, assign the first term directly
                    if product is None:
                        product = term
                    else:
                        # Otherwise, apply custom addition (minimum rule)
                        product = product + term  # This uses Pseudonumber.__add__
                    result[i][j] = product
        return Pseudomatrix(result)

    def trace(self):
        '''This function calculates the trace of a matrix, that is the sum of elements of its main diagonal '''
        check_type(self.matrix,allowed_type = (Pseudonumber,Pseudomatrix))
        # Initialize the trace_sum as the first element of the matrix
        trace_sum = self.matrix[0][0]
        for i in range(1,self.size):
            trace_sum += self.matrix[i][i]
        return trace_sum
        
# Outside the classes, make a function that acts as a constructor
def pseudomatrix_by_integer_matrix(integer_matrix):
        # call the check_type function to check types
        check_type(integer_matrix, allowed_type=int, operation="Matrix Initialization")
        # Turing integer nested list as matrices
        pseudonumber_matrix = [
        [Pseudonumber(item) for item in row]
        for row in integer_matrix
    ]
    # Create a Pseudomatrix with the converted matrix and return it
        return Pseudomatrix(pseudonumber_matrix)
         
                
        
        