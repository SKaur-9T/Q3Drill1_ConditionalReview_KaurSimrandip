# Conditional statements in python 
from pyscript import display, document 


def compute_average(e):
    # Get input values
    score1 = float(document.getElementById("score1").value)
    score2 = float(document.getElementById("score2").value)

    # Compute average
    average = (score1 + score2) / 2

    # Conditional logic
    if average >= 75:
        result = "Yes"
    else:
        result = "No"

    document.getElementById("output").innerHTML = (f"Average: {average:.1f}<br>"f"Passed? {result}")
