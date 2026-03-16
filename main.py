#drill 2
from pyscript import document, display

def area_triangle(base, height):
    return {'base': base, 'height': height}

def computing_area(e):
    document.getElementById('display').innerHTML = ' '

    base = int(document.getElementById('input1').value)
    height = int(document.getElementById('input2').value)

    area67 = (base * height) / 2
    triangle_info = area_triangle(base, height)

    display(f'With the values: Base: {base} and Height: {height}, The area is {area67}.', target='display')