#1
import re

def is_valid_course_code(code):
    pattern = r"^[A-Z]{2,3}\d{3}$"
    return bool(re.match(pattern, code))

print(is_valid_course_code("TEC001"))
print(is_valid_course_code("AU006"))


#2
def is_valid_hex(color_string):
    pattern = r"^#[0-9A-Fa-f]{6}$"
    return bool(re.match(pattern, color_string))

print(is_valid_hex("#FFFFFF")) 
print(is_valid_hex("#1a2b3c"))
print(is_valid_hex("#G12345"))


#3
def sum_numbers_in_text(text):
    numbers = re.findall(r"\d+", text)
    total = sum(int(num) for num in numbers)
    return total

input_text = "Today is January 16, 2025. The temperature is 11 degrees Celsius."
print(sum_numbers_in_text(input_text))


#4
def redact_phone_numbers(text):
    pattern = r"\+84\d+|\d{10}"
    return re.sub(pattern, "[REDACTED]", text)

input_msg = "You may reach Mr. Atkinson through his office number: +842439999999, or his cell: 0987654321"
print(redact_phone_numbers(input_msg))


#5
import random

def estimate_pi():
    try:
        points = int(input("How many random points to generate? "))
    except ValueError:
        print("Please enter a whole number.")
        return

    hits = 0
    
    for _ in range(points):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        
        if x**2 + y**2 < 1:
            hits += 1
            
    pi_approximation = 4 * (hits / points)
    
    print(f"Approximation of pi: {pi_approximation}")

estimate_pi()