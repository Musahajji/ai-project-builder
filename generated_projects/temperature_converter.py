def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def celsius_to_kelvin(celsius):
    return celsius + 273.15

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def fahrenheit_to_kelvin(fahrenheit):
    return (fahrenheit - 32) * 5/9 + 273.15

def kelvin_to_celsius(kelvin):
    return kelvin - 273.15

def kelvin_to_fahrenheit(kelvin):
    return (kelvin - 273.15) * 9/5 + 32

def convert_temperature(value, from_unit, to_unit):
    from_unit = from_unit.lower()
    to_unit = to_unit.lower()
    
    if from_unit == to_unit:
        return value
        
    converters = {
        ('celsius', 'fahrenheit'): celsius_to_fahrenheit,
        ('celsius', 'kelvin'): celsius_to_kelvin,
        ('fahrenheit', 'celsius'): fahrenheit_to_celsius,
        ('fahrenheit', 'kelvin'): fahrenheit_to_kelvin,
        ('kelvin', 'celsius'): kelvin_to_celsius,
        ('kelvin', 'fahrenheit'): kelvin_to_fahrenheit,
        ('c', 'f'): celsius_to_fahrenheit,
        ('c', 'k'): celsius_to_kelvin,
        ('f', 'c'): fahrenheit_to_celsius,
        ('f', 'k'): fahrenheit_to_kelvin,
        ('k', 'c'): kelvin_to_celsius,
        ('k', 'f'): kelvin_to_fahrenheit,
    }
    
    key = (from_unit, to_unit)
    if key in converters:
        return converters[key](value)
    
    raise ValueError(f"Conversion from {from_unit} to {to_unit} not supported")

if __name__ == "__main__":
    try:
        temp = float(input("Enter temperature value: "))
        from_u = input("From unit (Celsius/Fahrenheit/Kelvin or C/F/K): ").strip()
        to_u = input("To unit (Celsius/Fahrenheit/Kelvin or C/F/K): ").strip()
        result = convert_temperature(temp, from_u, to_u)
        print(f"{temp}° {from_u.upper()} = {result:.2f}° {to_u.upper()}")
    except ValueError as e:
        print(f"Error: {e}")
    except KeyboardInterrupt:
        print("\nOperation cancelled")