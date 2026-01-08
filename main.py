from js import document

def adding_number(e):
    num1 = float(document.getElementById("input1").value)
    num2 = float(document.getElementById("input2").value)

    average = (num1 + num2) / 2
    document.getElementById("result").innerText = f"The average is: {average}" #to get the average of the grades

    if average >= 75:
        document.getElementById("status").innerText = "hooray you passed" #to check if the student passed or failed
    else:
        document.getElementById("status").innerText = "bruh you failed" #to check if the student passed or failed