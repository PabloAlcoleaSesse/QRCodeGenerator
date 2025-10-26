import Interface.ASCII as ASCII

data: str 

def charToASCII(char: str) -> int:
    try: 
        if len(char) != 1:
            raise ValueError("Input must be a single character.")
        return ASCII.ASCII[char].value
    except KeyError:
        raise ValueError(f"Character '{char}' not in ASCII enumeration.")
    
def ASCIIToBinary(ascii_value: int) -> str:
    if not (0 <= ascii_value <= 127):
        raise ValueError("ASCII value must be in the range 0-127.")
    return format(ascii_value, '08b')  # 7-bit binary representation

def charToBinary(char: str) -> str:
    ascii_value = charToASCII(char)
    return ASCIIToBinary(ascii_value)

def stringToBinary(data: str) -> str:
    binary_string = ''
    for char in data:
        binary_string += charToBinary(char)
    return binary_string



    

   


