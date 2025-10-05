import tkinter

ventana = tkinter.Tk()
ventana.geometry("400x300")

def calcular():
    # Agafant els numeros de cada cuadre de la matriu
    Matriu[0] = e = GetNumer(0)
    Matriu[1] = i = GetNumer(1)
    Matriu[2] = a = GetNumer(2)
    Matriu[3] = f = GetNumer(3)
    Matriu[4] = j = GetNumer(4)
    Matriu[5] = b = GetNumer(5)
    Matriu[6] = g = GetNumer(6)
    Matriu[7] = k = GetNumer(7)
    Matriu[8] = c = GetNumer(8)
    Matriu[9] = h = GetNumer(9)
    Matriu[10] = l = GetNumer(10)
    Matriu[11] = d = GetNumer(11)

    # A partir d'aqui comencen els calculs
    plantilla = [[a],[b],[c],[d],
                [-e*a+e*a],[-e*b+f*a],[-e*c+g*a],[-e*d+h*a],
                [-i*a+i*a],[-i*b+j*a],[-i*c+k*a],[-i*d+l*a]]

    e2 = -e*a+e*a
    f2 = -e*b+f*a
    g2 = -e*c+g*a
    h2 = -e*d+h*a
    i2 = -i*a+i*a
    j2 = -i*b+j*a
    k2 = -i*c+k*a
    l2 = -i*d+l*a

    new_plantilla = [[a],[b],[c],[d],
                    [e2],[f2],[g2],[h2],
                    [-j2*e2+i2*f2],[-j2*f2+j2*f2],[-j2*g2+k2*f2],[-j2*h2+l2*f2]]

    i3 = -j2*e2+i2*f2
    j3 = -j2*f2+j2*f2
    k3 = -j2*g2+k2*f2
    l3 = -j2*h2+l2*f2

    z = l3 / k3
    y = (h2 - g2*z) / f2
    x = (d - b*y - c*z) / a

    # Mostrant la matriu resoltant i els resoltats en pantalla
    Ea = tkinter.Label(ventana, text = a)
    Ea.grid(row = 5, column = 0)
    Eb = tkinter.Label(ventana, text = b)
    Eb.grid(row = 5, column = 1)
    Ec = tkinter.Label(ventana, text = c)
    Ec.grid(row = 5, column = 2)
    Ed = tkinter.Label(ventana, text = d)
    Ed.grid(row = 5, column = 3)
    Ee = tkinter.Label(ventana, text = e2)
    Ee.grid(row = 6, column = 0)
    Ef = tkinter.Label(ventana, text = f2)
    Ef.grid(row = 6, column = 1)
    Eg = tkinter.Label(ventana, text = g2)
    Eg.grid(row = 6, column = 2)
    Eh = tkinter.Label(ventana, text = h2)
    Eh.grid(row = 6, column = 3)
    Ei = tkinter.Label(ventana, text = i3)
    Ei.grid(row = 7, column = 0)
    Ej = tkinter.Label(ventana, text = j3)
    Ej.grid(row = 7, column = 1)
    Ek = tkinter.Label(ventana, text = k3)
    Ek.grid(row = 7, column = 2)
    El = tkinter.Label(ventana, text = l3)
    El.grid(row = 7, column = 3)

    Ex = tkinter.Label(ventana, text = ("x =", x))
    Ex.grid(row = 8, column = 0)
    Ey = tkinter.Label(ventana, text = ("y =", y))
    Ey.grid(row = 8, column = 1)
    Ez = tkinter.Label(ventana, text = ("z =", z))
    Ez.grid(row = 8, column = 2)

def GetNumer(num):
    num2 = float(Matriu[num].get())
    return num2

BPrepara = tkinter.Button(ventana, text = "Calcular",  command = calcular)
BPrepara.grid(row = 4, column = 1)

# Creant la matriu d'entrada
WIDTH = 10
ROW = 0
COLUMN = 0
Matriu = []

for i in range(0,12,1):
    if i == 3 or i == 6 or i == 9:
        COLUMN += 1
    ROW += 1
    if ROW == 3:
        ROW = 0
    i = tkinter.Entry(ventana, width = WIDTH)
    Matriu.append(i)
    i.grid(row = ROW, column = COLUMN)

ventana.mainloop()