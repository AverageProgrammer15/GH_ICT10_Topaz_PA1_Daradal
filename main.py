from pyscript import document,display

def check_fever(e):
    document.getElementById("output").innerHTML = ""
    # Get Fahrenheit value from HTML input
    fahrenheit = float(document.getElementById("fahrenheit").value)

    # Convert Fahrenheit to Celsius
    celsius = (fahrenheit - 32) * 5 / 9

    # Determine fever using if-else
    if celsius >= 37.8:
        result = "Fever detected"
    else:
        result = "No fever"

    # Display output as float
    document.getElementById("output").innerHTML =  f"Temperature in Celsius: {float(celsius)}"
    display(result, target="output")
    
