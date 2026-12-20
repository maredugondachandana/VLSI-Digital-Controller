# Digital Controller - Python Validation
# Boolean equation: Y = NOT reset AND enable AND input_a AND input_b

def digital_controller(reset, enable, input_a, input_b):
    return (not reset) and enable and input_a and input_b


print("Reset Enable A B | Output")
print("--------------------------")

for i in range(16):
    reset = (i >> 3) & 1
    enable = (i >> 2) & 1
    input_a = (i >> 1) & 1
    input_b = i & 1

    output = int(digital_controller(reset, enable, input_a, input_b))

    print(f"  {reset}     {enable}    {input_a} {input_b} |   {output}")
