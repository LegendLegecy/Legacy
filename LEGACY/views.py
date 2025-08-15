from django.shortcuts import render 
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .form import Matrices
from .Maths import Math
import json
from .Legacy import MainThread
import threading
import pyttsx3
import os 
from numpy import array, linalg, dot, cross
import numpy as np

def contact_us(request):
    if os.path.exists("Messages"):
        pass
    else:
        os.mkdir('Messages')
    try:
        contact_us(request=request)
    except:
        pass
    
    
    if request.method == "POST":
        # Retrieve form data
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # Data to be written to config.json
        form_data = {
            'email': email,
            'subject': subject,
            'message': message
        }

        # Write data to a config.json file
        config_file_path = 'Messages/'+email.split('@')[0]+'.txt'  # Update the path to where you want to store the file

        # Open the JSON file and write the form data
        try:
            with open(config_file_path, 'w') as config_file:
                config_file.write('\n\n\n'+email+'\n'+subject+'\n'+message)
        except Exception as e:
            print(f"Error writing to config file: {e}")




# HOME PAGE
def home(request):
    try:
        contact_us(request=request)
    except:
        pass
    

    return render(request , 'home.html')






# MATH MODEL
def math(request):
    try:
        contact_us(request=request)
    except:
        pass
    
    
    data = {'image_numbers' : [1,2,3,4,5,6,7,8,]}
    return render(request , 'math.html',data)

def basic_math(request):
    try:
        contact_us(request=request)
    except:
        pass
    
    
    result = ''
    try:
        exp = request.POST.get("user_input")
        maths=Math()
        result = maths.basic_math(exp)
    except:
        pass
    data = {'result' : result}
    return render(request , 'basic_math.html',data)

def trigonometry(request):
    try:
        contact_us(request=request)
    except:
        pass
    
    
    result = ''
    try:
        exp = request.POST.get("user_input")
        maths=Math()
        result = maths.trigonometric(exp)
    except:
        pass
    data = {'result' : result}
    return render(request , 'trigonometry.html',data)

def matrices(request):
    try:
        contact_us(request=request)
    except:
        pass
    
    
    result = ''
    matrix_inputs_1 = []
    matrix_inputs_2 = []
    matrix_values_1 = []
    matrix_values_2 = []

    if request.method == "POST":
        form = Matrices(request.POST)
        
        if form.is_valid():
            order1 = form.cleaned_data['order1']
            order2 = form.cleaned_data['order2']
            
            # Generate input fields based on matrix order for Matrix 1
            if order1 == '1x1':
                matrix_inputs_1 = ['a11']
            elif order1 == '2x1':
                matrix_inputs_1 = ['a11', 'a21']
            elif order1 == '2x2':
                matrix_inputs_1 = ['a11', 'a12', 'a21', 'a22']
            elif order1 == '3x1':
                matrix_inputs_1 = ['a11', 'a21', 'a31']
            elif order1 == '3x2':
                matrix_inputs_1 = ['a11', 'a12', 'a21', 'a22', 'a31', 'a32']
            elif order1 == '3x3':
                matrix_inputs_1 = ['a11', 'a12', 'a13', 'a21', 'a22', 'a23', 'a31', 'a32', 'a33']
            elif order1 == '4x1':
                matrix_inputs_1 = ['a11', 'a21', 'a31', 'a41']
            elif order1 == '4x2':
                matrix_inputs_1 = ['a11', 'a12', 'a21', 'a22', 'a31', 'a32', 'a41', 'a42']
            elif order1 == '4x3':
                matrix_inputs_1 = ['a11', 'a12', 'a13', 'a21', 'a22', 'a23', 'a31', 'a32', 'a33', 'a41', 'a42', 'a43']
            elif order1 == '4x4':
                matrix_inputs_1 = ['a11', 'a12', 'a13', 'a14', 'a21', 'a22', 'a23', 'a24', 'a31', 'a32', 'a33', 'a34', 'a41', 'a42', 'a43', 'a44']
            
            # Generate input fields based on matrix order for Matrix 2
            if order2 == '1x1':
                matrix_inputs_2 = ['b11']
            elif order2 == '2x1':
                matrix_inputs_2 = ['b11', 'b21']
            elif order2 == '2x2':
                matrix_inputs_2 = ['b11', 'b12', 'b21', 'b22']
            elif order2 == '3x1':
                matrix_inputs_2 = ['b11', 'b21', 'b31']
            elif order2 == '3x2':
                matrix_inputs_2 = ['b11', 'b12', 'b21', 'b22', 'b31', 'b32']
            elif order2 == '3x3':
                matrix_inputs_2 = ['b11', 'b12', 'b13', 'b21', 'b22', 'b23', 'b31', 'b32', 'b33']
            elif order2 == '4x1':
                matrix_inputs_2 = ['b11', 'b21', 'b31', 'b41']
            elif order2 == '4x2':
                matrix_inputs_2 = ['b11', 'b12', 'b21', 'b22', 'b31', 'b32', 'b41', 'b42']
            elif order2 == '4x3':
                matrix_inputs_2 = ['b11', 'b12', 'b13', 'b21', 'b22', 'b23', 'b31', 'b32', 'b33', 'b41', 'b42', 'b43']
            elif order2 == '4x4':
                matrix_inputs_2 = ['b11', 'b12', 'b13', 'b14', 'b21', 'b22', 'b23', 'b24', 'b31', 'b32', 'b33', 'b34', 'b41', 'b42', 'b43', 'b44']

            matrix_values_1 = []
            rows1 = int(order1[0])  # Number of rows for Matrix 1
            cols1 = int(order1[2])  # Number of columns for Matrix 1
            index = 0

            for row in range(rows1):
                row_values = []
                for col in range(cols1):
                    input_name = f"matrix1_input_{index + 1}"  # Construct the input name
                    value = request.POST.get(input_name)  # Get the value from the POST data
                    
                    # Check if the value exists and is a valid integer
                    if value and value.isdigit():
                        row_values.append(int(value))  # Convert the value to an integer
                    else:
                        row_values.append(0)  # You can append a default value or handle errors here
                    index += 1
                matrix_values_1.append(row_values)

            matrix_values_2 = []
            rows2 = int(order2[0])  # Number of rows for Matrix 2
            cols2 = int(order2[2])  # Number of columns for Matrix 2
            index = 0

            for row in range(rows2):
                row_values = []
                for col in range(cols2):
                    input_name = f"matrix2_input_{index + 1}"  # Construct the input name
                    value = request.POST.get(input_name)  # Get the value from the POST data
                    
                    # Check if the value exists and is a valid integer
                    if value and value.isdigit():
                        row_values.append(int(value))  # Convert the value to an integer
                    else:
                        row_values.append(0)  # You can append a default value or handle errors here
                    index += 1
                matrix_values_2.append(row_values)


            # Now you can continue with your math logic
            maths = Math()

            result = maths.matrices(matrix_values_1 , matrix_values_2)
            
            
    else:
        form = Matrices()

    data = {'form': form, 'matrix_inputs_1': matrix_inputs_1, 'matrix_inputs_2': matrix_inputs_2, 'result': result}
    return render(request, 'matrices.html', data)

def combination(request):
    try:
        contact_us(request=request)
    except:
        pass
    
    
    result = ''
    try:
        n = request.POST.get("n")
        r = request.POST.get("r")
        maths=Math()
        result = maths.combinations(n=n , r=r)
    except:
        pass
    data = {'result' : result}
    return render(request , 'combination.html',data)

def permutation(request):
    try:
        contact_us(request=request)
    except:
        pass
    
    
    result = ''
    try:
        n = request.POST.get("n")
        r = request.POST.get("r")
        maths=Math()
        result = maths.permutations(n=n , r=r)
    except:
        pass
    data = {'result' : result}
    return render(request , 'permutation.html',data)

def factorize(request):
    try:
        contact_us(request=request)
    except:
        pass
    
    
    result = ''
    try:
        exp = request.POST.get("user_input")
        maths=Math()
        result = maths.factorize(exp)
    except:
        pass
    data = {'result' : result}
    return render(request , 'factorize.html',data)

def quadratic_equation(request):
    try:
        contact_us(request=request)
    except:
        pass
    
    
    result = ''
    try:
        exp = request.POST.get("user_input")
        maths=Math()
        result = maths.solve_quadratic(exp)
    except:
        pass
    data = {'result' : result}
    return render(request , 'quadratic_equation.html',data)

def discriminant(request):
    try:
        contact_us(request=request)
    except:
        pass
    
    
    result = ''
    try:
        exp = request.POST.get("user_input")
        maths=Math()
        result = maths.discriminant(exp)
    except:
        pass
    data = {'result' : result}
    return render(request , 'discriminant.html',data)

def factorial(request):
    try:
        contact_us(request=request)
    except:
        pass
    
    
    result = ''
    try:
        exp = request.POST.get("user_input")
        maths=Math()
        result = maths.factorials(exp)
    except:
        pass
    data = {'result' : result}
    return render(request , 'factorial.html',data)

def complex_numbers(request):
    try:
        contact_us(request=request)
    except:
        pass
    
    
    result = ''
    try:
        A = request.POST.get("A")
        B = request.POST.get("B")
        operation = request.POST.get("operation")
        maths=Math()
        result = maths.complx(A,B,operation) 
    except Exception as e:
        print(e)
        pass
    data = {'result' : result}
    return render(request , 'complex-numbers.html',data)

def graph(request):
    try:
        contact_us(request=request)
    except:
        pass
    
    
    result = ''
    try:
        exp = request.POST.get("user_input")
        maths=Math()
        result = maths.graph(exp)
    except:
        pass
    data = {'result' : result}
    return render(request , 'graph.html',data)

def bionomial_theorem(request):
    try:
        contact_us(request=request)
    except:
        pass
    
    
    result = ''
    try:
        a = request.POST.get("a")
        b = request.POST.get("a")
        n = request.POST.get("n")
        maths=Math()
        result = maths.bionomial_theorem(a,b,n) 
    except Exception as e:
        print(e)
        pass
    data = {'result' : result}
    return render(request , 'bionomial-theorem.html',data)

def vector(request):
    try:
        contact_us(request=request)
    except:
        pass

    def format_vector(vector):
        """Formats a vector [i, j, k] into a string representation."""
        return f"{vector[0]:.2f}i + {vector[1]:.2f}j + {vector[2]:.2f}k"
    
    response_data = {}

    if request.method == "POST":
        try:
            # Extract number of vectors
            num_vectors = int(request.POST.get("num_vectors", 0))
            vectors = []
            labels = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J']  # Can extend up to 10 vectors

            # Extract vector components
            for n in range(num_vectors):
                i = float(request.POST.get(f"vector_{n}_i", 0))
                j = float(request.POST.get(f"vector_{n}_j", 0))
                k = float(request.POST.get(f"vector_{n}_k", 0))
                vectors.append([i, j, k])

            vectors = array(vectors)

            # Compute unit vectors
            unit_vectors = []
            for vector in vectors:
                magnitude = linalg.norm(vector)
                unit_vectors.append(vector / magnitude if magnitude != 0 else [0, 0, 0])

            # Parse and perform the operation
            operation = request.POST.get("operation", "").strip()
            result = None

            if operation:
                if '*' in operation:  # Scalar multiplication
                    scalar, vector_label = operation.split('*')
                    scalar = float(scalar.strip())
                    vector = vectors[ord(vector_label.strip()) - ord('A')]
                    result = scalar * vector
                elif operation.startswith('|') and operation.endswith('|'):  # Magnitude
                    vector_label = operation[1:-1].strip()
                    vector = vectors[ord(vector_label) - ord('A')]
                    result = linalg.norm(vector)
                else:  # Vector addition, subtraction, dot product, or cross product
                    vector1_label, operator, vector2_label = operation[0], operation[1], operation[2]
                    vector1 = vectors[ord(vector1_label) - ord('A')]
                    vector2 = vectors[ord(vector2_label) - ord('A')]
                    if operator == '+':
                        result = vector1 + vector2
                    elif operator == '-':
                        result = vector1 - vector2
                    elif operator == '.':
                        result = dot(vector1, vector2)
                    elif operator == 'x':
                        result = cross(vector1, vector2)

            # Prepare response data with vector labels like A, B, C, etc.
            response_data = {
                "vectors": "".join([f"\n{labels[i]}: {format_vector(vectors[i])}" for i in range(num_vectors)]),
                "unit_vectors": "".join([f"\n{labels[i]}: {format_vector(unit_vectors[i])}" for i in range(num_vectors)]),
                "operation": operation,
                "result": format_vector(result) if isinstance(result, np.ndarray) else result,
            }

        except Exception as e:
            response_data = {"error": str(e)}

    return render(request, 'vector.html', {"response_data": response_data})

def series(request):
    try:
        contact_us(request=request)
    except:
        pass
    result = None
    error = None
    d = None
    r = None

    if request.method == "POST":
        # Get input values from the form
        a1 = float(request.POST.get('a1'))
        n = int(request.POST.get('n'))
        try:
            d = float(request.POST.get('d'))  # Default to 0 if no value for 'd'
        except:
            r = float(request.POST.get('r'))  # Default to 0 if no value for 'r'
        
        series_type = request.POST.get('series_type')
        formula_type = request.POST.get('formula_type')

        if series_type == "arithmetic":
            if formula_type == "nth_term":
                # Arithmetic sequence (nth term)
                an = a1 + (n - 1) * d
                result = {'an': an}
            elif formula_type == "sum":
                # Sum of first n terms (Arithmetic)
                Sn = (n / 2) * (2 * a1 + (n - 1) * d)
                result = {'Sn': Sn}
            elif formula_type == "sum_infinite":
                # Sum of infinite terms (Arithmetic)
                if d == 0:
                    Sn_inf = a1 / (1 - d)
                    result = {'Sn_inf': Sn_inf}
                else:
                    result = {'error': 'Infinite sum not possible for non-zero common difference'}

            elif formula_type == "common_difference":
                # Find common difference (Arithmetic)
                d_calculated = (a1 - a1) / (n - 1)
                result = {'d_calculated': d_calculated}

        elif series_type == "geometric":
            if formula_type == "nth_term":
                # Geometric sequence (nth term)
                an = a1 * (r ** (n - 1))
                result = {'an': an}
            elif formula_type == "sum":
                # Sum of first n terms (Geometric)
                Sn = a1 * (1 - r ** n) / (1 - r) if r != 1 else a1 * n  # Sum of first n terms
                result = {'Sn': Sn}
            elif formula_type == "sum_infinite":
                # Sum of infinite terms (Geometric)
                if r < 1:
                    Sn_inf = a1 / (1 - r)
                    result = {'Sn_inf': Sn_inf}
                else:
                    result = {'error': 'Infinite sum only possible for |r| < 1'}

            elif formula_type == "common_ratio":
                # Find common ratio (Geometric)
                r_calculated = (a1 / a1)
                result = {'r_calculated': r_calculated}

        else:
            error = "Invalid series type"

    return render(request, "calculate-series.html", {"result": result, "error": error})















# LAUNCH MODEL
def greet():
        from termcolor import colored    
        from datetime import datetime
        from pyttsx3 import init
        from json import load
        import win32com

        
        def load_config():
            with open("Legacy_config.json", "r") as f:
                config = load(f)
            return config


        name = load_config().get("Name")
        # print(name)
        def speak(text):
            if name == "Legacy":
                engine = init("sapi5")
                voice = engine.getProperty("voices")
                engine.setProperty("voice", voice[1].id)
                engine.say(text)
                engine.runAndWait()

            elif name == "Legacy":
                engine = init("sapi5")
                voice = engine.getProperty("voices")
                engine.setProperty("voice", voice[0].id)
                engine.say(text)
                engine.runAndWait()

            elif  name == "Legacy":
                speaker = win32com.client.Dispatch("SAPI.SpVoice")
                speaker.Speak(text)

            else:
                engine = init("sapi5")
                voice = engine.getProperty("voices")
                engine.setProperty("voice", voice[1].id)
                engine.say(text)
                engine.runAndWait()

        def wish():
            hour = int(datetime.now().hour)
            minut = int(datetime.now().minute)

            if hour >= 0 and hour <= 9:
                print(colored("Good Morning", "cyan"))
                speak("Good Morning")

            elif hour >= 10 and hour <= 13:
                print(colored("Good Noon", "cyan"))
                speak("Good Noon")

            elif hour >= 14 and hour <= 15:
                print(colored("Good Afternoon", "cyan"))
                speak("Good Afternoon")

            elif hour >= 16 and hour <= 17:
                print(colored("Good Evening", "cyan"))
                speak("Good Evening")

            elif hour >= 18 and hour <= 24:
                print(colored("Good Night", "cyan"))
                speak("Good Night")

            if hour > 12:
                hours = f"{hour-12}:{minut} PM"
            else:
                hours = f"{hour}:{minut} AM"
            print(colored(f"{hours}", "light_green"))
            speak(f"its {hours}")

            speak(f"Legacy is here to assisst you Sir .")

        wish()

def Legacy(request):
    # Render the Legacy page template
    response = render(request, 'Legacy.html')
    # Run the greet function in the background using threading
    threading.Thread(target=greet).start()
    return response

def process_query(request):
    data = {'command' : None}
    if request.method == 'POST':
        query = request.POST.get('query', '')  # Get the query from POST data
        query = query.lower()
        print()
        print(query)
        print()

        data={"command": query}
        
        a = MainThread()
        a.taskExecution(query=query)
    
    print(data)
    return render(request, 'Legacy.html',data)






# FEATURES
def commands(request):
    try:
        contact_us(request=request)
    except:
        pass
    return render(request , 'commands.html')


