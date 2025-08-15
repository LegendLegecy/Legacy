import re
from ast import literal_eval
from termcolor import colored
from sympy import symbols, factor
from math import sin , cos , tan , sqrt , isclose , radians , perm , comb , factorial
from numpy import linalg , array , dot , cross
import numpy as np
from matplotlib.pyplot import figure, plot, title, xlabel, ylabel, xticks, grid, axhline, axvline, xlim, show
import matplotlib.pyplot as plt











class Math():
    # try:
        def basic_math(self , expression):
            try:
                result = eval(expression)
                return result 
            except Exception as e:
                print( f"Error: {str(e)}" )

        def trigonometric(self , equation):
            # Mapping trigonometric functions to math operations
            trig_functions = {
                "sin": sin,
                "cos": cos,
                "tan": tan,
                "cosec": lambda x: float('inf') if sin(x) == 0 else 1 / sin(x),
                "sec": lambda x: float('inf') if cos(x) == 0 else 1 / cos(x),
                "cot": lambda x: float('inf') if tan(x) == 0 else 1 / tan(x),
            }

            # Evaluate half-angle formulas
            def evaluate_half_angle(trig_name, angle_radians):
                if trig_name == "sin":
                    return sqrt((1 - cos(angle_radians)) / 2)
                elif trig_name == "cos":
                    return sqrt((1 + cos(angle_radians)) / 2)
                elif trig_name == "tan":
                    return sqrt((1 - cos(angle_radians)) / (1 + cos(angle_radians)))

            # Evaluate double-angle formulas
            def evaluate_double_angle(trig_name, angle_radians):
                if trig_name == "sin":
                    return 2 * sin(angle_radians) * cos(angle_radians)
                elif trig_name == "cos":
                    return cos(angle_radians)**2 - sin(angle_radians)**2
                elif trig_name == "tan":
                    return 2 * tan(angle_radians) / (1 - tan(angle_radians)**2)

            # Evaluate a single term
            def evaluate_single_term(term):
                for trig_name in trig_functions:
                    if trig_name in term:
                        # Extract angle within parentheses
                        angle_str = term[term.index("(") + 1:term.index(")")]
                        try:
                            angle = eval(angle_str)  # Evaluate angle
                            radian_angle = radians(angle)  # Convert to radians
                        except Exception as e:
                            raise ValueError(f"Error evaluating angle '{angle_str}': {e}")

                        # Handle tan(90) and similar undefined cases
                        if trig_name == "tan" and (angle % 180) == 90:
                            return float('inf')

                        # Check for half-angle or double-angle
                        if "2*" in term:  # Double-angle formula
                            return evaluate_double_angle(trig_name, radian_angle)
                        elif "/2" in term:  # Half-angle formula
                            return evaluate_half_angle(trig_name, radian_angle)
                        else:  # Regular trigonometric calculation
                            return trig_functions[trig_name](radian_angle)

                # If the term is a plain number
                try:
                    return float(term)
                except ValueError:
                    raise ValueError(f"Invalid term: '{term}'.")

            # Evaluate a full expression
            def evaluate_expression(expr):
                terms = expr.replace(" ", "").split("+")  # Split by '+'
                total = 0
                for term in terms:
                    if "-" in term:  # Handle subtraction
                        sub_terms = term.split("-")
                        total += evaluate_single_term(sub_terms[0])
                        total -= sum(evaluate_single_term(st) for st in sub_terms[1:])
                    else:
                        total += evaluate_single_term(term)
                return total

            # Main function to handle the equation
            def handle_expressions(expr):
                if "=" in expr:  # Handle equations with '='
                    lhs, rhs = expr.split("=")
                    lhs_value = evaluate_expression(lhs.strip())
                    rhs_value = evaluate_expression(rhs.strip())
                    if isclose(lhs_value, rhs_value, rel_tol=1e-9):
                        return f"L.H.S = {lhs_value:.4f} , R.H.S = {rhs_value:.4f} => The equation is balanced."
                    else:
                        return f"L.H.S = {lhs_value:.4f} , R.H.S = {rhs_value:.4f} => The equation is not balanced."
                else:  # Handle single expressions
                    value = evaluate_expression(expr.strip())
                    return f"Evaluated expression: {value:.4f}"

            # Process the input equation or expression
            return handle_expressions(equation)

        def discriminant(self, equation):
            # Remove spaces and handle '+' sign
            equation = equation.replace(" ", "").replace("+", "")
            
            # Use regex to find coefficients a, b, and c
            pattern = r"([+-]?\d*)x\^2([+-]?\d*)x([+-]?\d+)"
            match = re.match(pattern, equation)

            if not match:
                print("Invalid equation format.")
                return
            
            # Extract coefficients
            a = int(match.group(1)) if match.group(1) not in ["", "+", "-"] else int(match.group(1) + "1")
            b = int(match.group(2)) if match.group(2) not in ["", "+", "-"] else int(match.group(2) + "1")
            c = int(match.group(3))

            # Calculate the discriminant (b^2 - 4ac)
            discriminant_value = b**2 - 4 * a * c

            # Check if the discriminant is positive, negative, or zero
            if discriminant_value > 0:
                # Two real and distinct roots
                root1 = (-b + sqrt(discriminant_value)) / (2 * a)
                root2 = (-b - sqrt(discriminant_value)) / (2 * a)
                return f"The roots are real and distinct:\n x1 = {root1}\n x2 = {root2}"
            elif discriminant_value == 0:
                # One real and repeated root
                root = -b / (2 * a)
                return f"The root is real and repeated:\n x = {root}"
            else:
                # Complex roots
                real_part = -b / (2 * a)
                imaginary_part = sqrt(-discriminant_value) / (2 * a)
                return f"The roots are complex:\n x1 = {real_part} + {imaginary_part}i\n x2 = {real_part} - {imaginary_part}i"

        def factorize(self, equation):
            # Remove spaces and handle '+' sign
            equation = equation.replace(" ", "").replace("+", "")

            # Regex pattern for quadratic equations
            pattern_quadratic = r"([+-]?\d*)x\^2([+-]?\d*)x([+-]?\d+)"
            match_quadratic = re.match(pattern_quadratic, equation)

            if match_quadratic:
                # Handle missing coefficients
                a = int(match_quadratic.group(1) if match_quadratic.group(1) not in ["", "+", "-"] else (match_quadratic.group(1) + "1"))
                b = int(match_quadratic.group(2) if match_quadratic.group(2) not in ["", "+", "-"] else (match_quadratic.group(2) + "1"))
                c = int(match_quadratic.group(3))

                # Calculate the discriminant
                discriminant = b ** 2 - 4 * a * c

                if discriminant > 0:
                    # Two real and distinct roots
                    root1 = (-b + sqrt(discriminant)) / (2 * a)
                    root2 = (-b - sqrt(discriminant)) / (2 * a)
                    return f"{a}(x - {root1})(x - {root2})"
                elif discriminant == 0:
                    # One real root (repeated)
                    root = -b / (2 * a)
                    return f"{a}(x - {root})^2"
                else:
                    # Complex roots
                    return "This quadratic equation cannot be factorized into real numbers (complex roots)."

            # Regex pattern for cubic equations
            pattern_cubic = r"([+-]?\d*)x\^3([+-]?\d*)x\^2([+-]?\d*)x([+-]?\d+)"
            match_cubic = re.match(pattern_cubic, equation)

            if match_cubic:
                a = int(match_cubic.group(1) if match_cubic.group(1) not in ["", "+", "-"] else (match_cubic.group(1) + "1"))
                b = int(match_cubic.group(2) if match_cubic.group(2) not in ["", "+", "-"] else (match_cubic.group(2) + "1"))
                c = int(match_cubic.group(3) if match_cubic.group(3) not in ["", "+", "-"] else (match_cubic.group(3) + "1"))
                d = int(match_cubic.group(4))

                # Define the variable
                x = symbols("x")

                # Define the cubic polynomial
                polynomial = a * x ** 3 + b * x ** 2 + c * x + d

                # Factor the cubic polynomial
                factorized_form = factor(polynomial)

                if factorized_form == polynomial:
                    return f"The cubic equation is irreducible."
                else:
                    return f"Factorized form: {str(factorized_form).replace('**', '^').replace('*', '')}"

            # Regex pattern for quartic equations
            pattern_quartic = r"([+-]?\d*)x\^4([+-]?\d*)x\^3([+-]?\d*)x\^2([+-]?\d*)x([+-]?\d+)"
            match_quartic = re.match(pattern_quartic, equation)

            if match_quartic:
                a = int(match_quartic.group(1) if match_quartic.group(1) not in ["", "+", "-"] else (match_quartic.group(1) + "1"))
                b = int(match_quartic.group(2) if match_quartic.group(2) not in ["", "+", "-"] else (match_quartic.group(2) + "1"))
                c = int(match_quartic.group(3) if match_quartic.group(3) not in ["", "+", "-"] else (match_quartic.group(3) + "1"))
                d = int(match_quartic.group(4) if match_quartic.group(4) not in ["", "+", "-"] else (match_quartic.group(4) + "1"))
                e = int(match_quartic.group(5))

                # Define the variable
                x = symbols("x")

                # Define the quartic polynomial
                polynomial = a * x ** 4 + b * x ** 3 + c * x ** 2 + d * x + e

                # Factor the quartic polynomial
                factorized_form = factor(polynomial)

                if factorized_form == polynomial:
                    return f"The quartic equation is irreducible."
                else:
                    return f"Factorized form: {str(factorized_form).replace('**', '^').replace('*', '')}"

            # If the equation doesn't match any of the above formats
            return "Invalid equation format."

        def matrices(self, matrix1, matrix2):
            results = {}  # Create a dictionary to store the results
            
            try:

                # Ensure all elements in the matrices are numeric
                if not all(isinstance(item, (int, float)) for row in matrix1 for item in row):
                    raise ValueError("Matrix 1 contains non-numeric values.")
                if not all(isinstance(item, (int, float)) for row in matrix2 for item in row):
                    raise ValueError("Matrix 2 contains non-numeric values.")

                # Convert matrices to numpy arrays and ensure they are numeric
                from numpy import array
                A = array(matrix1, dtype=float)
                B = array(matrix2, dtype=float)

                # Check if the matrices can be added (same shape)
                if A.shape == B.shape:
                    C = A + B
                    results['addition'] = C
                else:
                    results['addition'] = "Matrices must have the same dimensions for addition."

                # Check if the matrices can be added (same shape)
                if A.shape == B.shape:
                    C = A - B
                    results['subtraction1'] = C
                else:
                    results['subtraction1'] = "Matrices must have the same dimensions for addition."

                # Check if the matrices can be added (same shape)
                if A.shape == B.shape:
                    C = B - A
                    results['subtraction2'] = C
                else:
                    results['subtraction2'] = "Matrices must have the same dimensions for addition."

                # Check if the matrices can be multiplied (columns of A must equal rows of B)
                from numpy import dot
                if A.shape[1] == B.shape[0]:
                    D = dot(A, B)
                    results['multiplication'] = D
                else:
                    results['multiplication'] = "Matrices cannot be multiplied due to incompatible dimensions."

                # Matrix determinant and inverse calculations only for square matrices
                from numpy import linalg
                if A.shape[0] == A.shape[1]:
                    det_A = linalg.det(A)
                    inv_A = linalg.inv(A) if det_A != 0 else "Not invertible"
                    results['determinant_A'] = f"{det_A:.2f}"
                    results['inverse_A'] = inv_A
                else:
                    results['A_square'] = "Matrix A is not square, determinant and inverse not possible."

                if B.shape[0] == B.shape[1]:
                    det_B = linalg.det(B)
                    inv_B = linalg.inv(B) if det_B != 0 else "Not invertible"
                    results['determinant_B'] = f"{det_B:.2f}"
                    results['inverse_B'] = inv_B
                else:
                    results['B_square'] = "Matrix B is not square, determinant and inverse not possible."

            except (ValueError, SyntaxError) as e:
                results['error'] = f"Invalid input. Ensure the matrices are formatted correctly as lists of numbers.\n{e}"

            return results

        def solve_quadratic(self ,  equation):
            try:
                # Remove spaces and handle '+' sign
                equation = equation.replace(" ", "").replace("+", "")
                
                # Use regex to find coefficients a, b, and c
                pattern = r"([+-]?\d*)x\^2([+-]?\d*)x([+-]?\d+)"
                match = re.match(pattern, equation)

                if not match:
                    return "Invalid equation format."
                    return
                
                # Extract coefficients
                a = int(match.group(1)) if match.group(1) not in ["", "+", "-"] else int(match.group(1) + "1")
                b = int(match.group(2)) if match.group(2) not in ["", "+", "-"] else int(match.group(2) + "1")
                c = int(match.group(3))

                # Calculate the discriminant
                discriminant = b**2 - 4 * a * c

                # Check the nature of the discriminant
                if discriminant > 0:
                    # Two real and distinct roots
                    root1 = (-b + sqrt(discriminant)) / (2 * a)
                    root2 = (-b - sqrt(discriminant)) / (2 * a)
                    return f"\nThe roots are real and distinct: x1 = {root1}, x2 = {root2}"
                elif discriminant == 0:
                    # One real and repeated root
                    root = -b / (2 * a)
                    return f"\nThe root is real and repeated: x = {root}"
                else:
                    # Complex roots
                    real_part = -b / (2 * a)
                    imaginary_part = sqrt(-discriminant) / (2 * a)
                    return f"\nThe roots are complex: x1 = {real_part} + {imaginary_part}i, x2 = {real_part} - {imaginary_part}i"
            
            except Exception as e:
                print(f"\nAn error occurred: {e}")

        def permutations(self, n, r):
            result = perm(int(n), int(r))  # Using the built-in perm function
            return result

        def combinations(self, n, r):
            result = comb(int(n), int(r))  # Using the built-in perm function
            return result

        def bionomial_theorem(self , a: str, b: str, n: str):
            """
            Perform the binomial expansion of (a + b)^n, evaluate its terms, and return the details as a dictionary.

            Parameters:
                a (str): Variable name for the first term.
                b (str): Variable name for the second term.
                n (str): Power to which the binomial is raised (string format).
                a_val (float): Numerical value of the first term.
                b_val (float): Numerical value of the second term.

            Returns:
                dict: Dictionary containing formatted string results of expansion and evaluated details.
            """
            # Convert n from string to integer
            
            a_val = int(a)  # Convert string to integer for a
            b_val = int(b)  # Convert string to integer for b
            n = int(n)

            expansion_terms = []
            term_details = []

            for r in range(n + 1):
                coeff = comb(n, r)  # Calculate C(n, r)

                # Format the term based on its position
                if r == 0:
                    term = f"({a}^{n})"  # First term
                elif r == n:
                    term = f"({b}^{n})"  # Last term
                else:
                    if coeff == 1:
                        term = f"({a}^{n - r})({b}^{r})"  # Coefficient of 1
                    else:
                        term = f"{coeff}({a}^{n - r})({b}^{r})"  # General term

                expansion_terms.append(term)

                # Calculate the term value
                term_value = coeff * (a_val ** (n - r)) * (b_val ** r)
                term_details.append({
                    "term_index": r + 1,
                    "coefficient": coeff,
                    "a_power": n - r,
                    "b_power": r,
                    "term_value": term_value,
                })

            expansion_string = " + ".join(expansion_terms)
            total_result = sum(term["term_value"] for term in term_details)

            # Prepare formatted output for each section
            result = {
                "formatted_expansion": f"The expansion of ({a} + {b})^{n} is:             {expansion_string}",
                "formatted_evaluated_result": f"The evaluated result is:   {total_result}",
                "formatted_terms": [
                    f"T_{term['term_index']} = {term['coefficient']} * {a}^{term['a_power']} * {b}^{term['b_power']} = {term['term_value']}"
                    for term in term_details
                ]
            }

            return result

        def complx(self, num1, num2, operation):
            # Function to perform operations on complex numbers
            def perform_operation(operation , complex_num1 , complex_num2):
                    result = eval(f"{complex_num1}{operation}{complex_num2}")
                    return result

            try:
                # Convert inputs to complex numbers
                num1 = num1.replace('i', 'j')  # Python uses 'j' for imaginary numbers
                num2 = num2.replace('i', 'j')
                complex_num1 = complex(num1)
                complex_num2 = complex(num2)

                # Perform the operation
                result = perform_operation(operation, complex_num1, complex_num2)
                
                if isinstance(result, str):  # Error message
                    print(colored(result, "red"))
                    return result

                # Format the result
                result_message = (
                    f"Result of {complex_num1} {operation} {complex_num2}: {result}"
                    .replace("j", "i")  # Replace 'j' with 'i' for user display
                )
                print(colored(result_message, "green"))
                return result_message

            except ValueError as e:
                print(colored(f"Error: Invalid complex number input - {e}", "red"))
            except Exception as e:
                print(colored(f"An unexpected error occurred: {e}", "red"))

        def factorials(self , expression):
                # Find all numbers followed by '!' and replace them with their factorial values
                def replace_factorial(match):
                    number = int(match.group(1))
                    return str(factorial(number))

                # Replace all occurrences of "number!" with the computed factorial
                expression_with_factorials = re.sub(r'(\d+)!', replace_factorial, expression)
                
                # Evaluate the final expression safely
                try:
                    result = eval(expression_with_factorials)
                    print( colored( result ,"light_green") )
                    return result
                except Exception as e:
                    print( colored( f"Error evaluating expression: {e}","red" ) )

        def graph(self ,variable):
            from matplotlib.widgets import Slider
            variable = variable.replace(" ", '')

            # Parse the variable input
            value = variable.split("(")[0]
            angle = variable.split("(")[-1].split("x)")[0]
            angle = int(angle) if angle else 1

            # Define a dense range of x values for a smoother curve
            x_values = np.linspace(-120, 120, 1000)

            # Calculate sine, cosine, and tangent values
            sin_x = np.sin(np.radians(angle * x_values))
            cos_x = np.cos(np.radians(angle * x_values))
            tan_x = np.tan(np.radians(angle * x_values))

            # Avoid division by zero using NumPy's where function with error suppression
            with np.errstate(divide='ignore', invalid='ignore'):
                cosec_x = np.where(sin_x != 0, 1 / sin_x, np.nan)
                sec_x = np.where(cos_x != 0, 1 / cos_x, np.nan)
                cot_x = np.where(tan_x != 0, 1 / tan_x, np.nan)

            # Select y_values based on the variable input
            if value == 'tan':
                y_values = tan_x
            elif value == 'cos':
                y_values = cos_x
            elif value == 'sin':
                y_values = sin_x
            elif value == 'cot':
                y_values = cot_x
            elif value == 'cosec':
                y_values = cosec_x
            elif value == 'sec':
                y_values = sec_x
            else:
                print('Sorry, not recognized.')
                return 'failure'

            # Handle discontinuities by setting y_values to NaN where needed
            y_values[np.abs(y_values) > 10] = np.nan  # Treat large values as discontinuities

            # Create the plot
            fig, ax = plt.subplots(figsize=(10, 5))
            line, = ax.plot(x_values, y_values, color='b')  # Smooth curve without markers
            ax.set_title(f'Graph of {variable}')
            ax.set_xlabel('x (degrees)')
            ax.set_ylabel(f'{variable}')
            ax.grid(True)
            ax.axhline(0, color='black', linewidth=0.5, ls='--')
            ax.axvline(0, color='black', linewidth=0.5, ls='--')
            ax.set_xlim(-120, 120)
            ax.set_ylim(-10, 10)

            # Add a slider for zoom control
            def update_zoom(val):
                """Update the zoom level based on slider value."""
                zoom_level = slider.val
                ax.set_xlim(-120 * zoom_level, 120 * zoom_level)  # Zoom in and out on x-axis
                ax.set_ylim(-10 * zoom_level, 10 * zoom_level)    # Zoom in and out on y-axis
                ax.relim()
                ax.autoscale_view()
                plt.draw()

            # Set up the zoom slider
            ax_slider = plt.axes([0.2, 0.02, 0.6, 0.03], facecolor='lightgoldenrodyellow')
            slider = Slider(ax_slider, 'Zoom', valmin=0.1, valmax=1.9, valinit=1, valstep=0.05)
            slider.on_changed(update_zoom)

            # Show the plot
            plt.show()

            # Save the plot as an image
            image_path = f'static\\graph.png'
            fig.savefig(image_path, dpi=300, bbox_inches='tight')  # Save with high resolution
            print(f"Graph saved as {image_path}")

            return 'success'

        def vector(self ):

                    vectors = []
                    labels = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']  # Extend if you need more labels
                    
                    # Step 2: Collect each vector's i, j, k components
                    for n in range(num_vectors):
                        label = labels[n]
                        print(colored(f"\nEnter components for vector {label}:","cyan"))
                        i = float(input(f"Enter i component for {label}: "))
                        j = float(input(f"Enter j component for {label}: "))
                        k = float(input(f"Enter k component for {label}: "))
                        vectors.append([i, j, k])
                    
                    vectors = array(vectors)
                    print(colored("\nVectors entered:","light_green"))
                    for idx, vector in enumerate(vectors):
                        print(f"{labels[idx]}: {vector}")
                    
                    # Step 3: Calculate and return unit vectors for each vector
                    unit_vectors = []
                    for vector in vectors:
                        magnitude = linalg.norm(vector)  # Calculate the magnitude
                        unit_vector = vector / magnitude if magnitude != 0 else [0, 0, 0]  # Handle zero vector case
                        unit_vectors.append(unit_vector)
                    
                    print(colored("\nUnit vectors:","blue"))
                    for idx, unit_vector in enumerate(unit_vectors):
                        rounded_vector = [f"{component:.1f}" for component in unit_vector]  # Format each component to 1 decimal place
                        print(colored(f"Unit vector of {labels[idx]}: {rounded_vector}","cyan"))
                    
                    # Step 4: Perform operations on vectors
                    while True:
                        operation = input(colored("\nEnter the operation (e.g., A+B, A-B etc or 'exit' to stop): ","cyan")).strip()
                        
                        if operation.lower() == 'exit':
                            break

                        try:
                            # Handle scalar multiplication (e.g., 2*A)
                            if '*' in operation:
                                scalar, vector_label = operation.split('*')
                                scalar = float(scalar.strip())
                                vector = vectors[labels.index(vector_label.strip())]
                                result = scalar * vector
                                print(colored(f"\nResult of {scalar} * {vector_label}: {result}","light_green"))

                            # Handle magnitude operation (e.g., |A+B| or |B|)
                            elif operation.startswith('|') and operation.endswith('|'):
                                inside = operation[1:-1]  # Extract the part inside the vertical bars
                                
                                if len(inside) == 1:  # Single vector magnitude (e.g., |A|)
                                    vector_label = inside
                                    vector = vectors[labels.index(vector_label)]
                                    magnitude = linalg.norm(vector)
                                    print(colored(f"\nMagnitude of {vector_label}: {magnitude:.2f}","light_green"))
                                elif len(inside) == 3:  # Operation inside magnitude (e.g., |A+B|)
                                    vector1_label, operator, vector2_label = inside[0], inside[1], inside[2]

                                    vector1 = vectors[labels.index(vector1_label)]
                                    vector2 = vectors[labels.index(vector2_label)]

                                    if operator == '+':
                                        result = vector1 + vector2
                                    elif operator == '-':
                                        result = vector1 - vector2
                                    else:
                                        raise ValueError(colored("Invalid operator in magnitude operation.","light_red"))
                                    
                                    magnitude = linalg.norm(result)
                                    print(colored(f"\nMagnitude of {vector1_label} {operator} {vector2_label}: {magnitude:.2f}","light_green"))
                                else:
                                    raise ValueError(colored("Invalid magnitude operation format.","light_red"))
                            else:
                                # Extract vectors from the input operation
                                vector1_label, operator, vector2_label = operation[0], operation[1], operation[2]

                                vector1 = vectors[labels.index(vector1_label)]
                                vector2 = vectors[labels.index(vector2_label)]

                                if operator == '+':
                                    result = vector1 + vector2
                                    print(colored(f"\nResult of {vector1_label} + {vector2_label}: {result}","light_cyan"))
                                elif operator == '-':
                                    result = vector1 - vector2
                                    print(colored(f"\nResult of {vector1_label} - {vector2_label}: {result}","light_cyan"))
                                elif operator == '.':  # Dot product
                                    result = dot(vector1, vector2)
                                    print(colored(f"\nDot product of {vector1_label} · {vector2_label}: {result}","light_cyan"))
                                elif operator == 'x':  # Cross product
                                    result = cross(vector1, vector2)
                                    print(colored(f"\nCross product of {vector1_label} × {vector2_label}: {result}","light_cyan"))
                                else:
                                    print(colored("Invalid operator. Please use +, -, ., × or '*' for valid operations."))
                        except (ValueError, IndexError):
                            print(colored("Invalid operation format or vector label. Please try again.","light_red"))
                    
                    return unit_vectors
