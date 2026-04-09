#ejercicio 1---Escriba "Hola Mundo" en pantalla---------------------------------------------------------------------------
print("hola mundo")
#ejercicio 2--Escriba un programa que pida su nombre y luego lo muestre en pantalla.--------
nombre=input("Ingrresar nombre")
print(nombre)
#ejercicio 3--Escribe un programa que pida su nombre y luego lo muestre en pantalla junto con el mensaje "Bienvenido" ---------------------------
nombre2 = input("Ingrese su nombre: ")
print("nombre del usuario "+nombre)
#ejercicio 4-Escribe un programa que pida su nombre y luego lo muestre en pantalla junto con el mensaje "Bienvenido" (use una variable para guardar el nombre y concatene usando ,).
nombre3=input("Ingresar nombre")
variable="bienvenido"+nombre3
print(variable)
#ejercicio 5--Escriba un programa que identifique el tipo de dato ingresado. Debe identificar un int, float y string (Use la función type()).
dato = input("Ingrese un dato: ")
if "." in dato:
    dato = float(dato)
else:
    dato = int(dato)
if type(dato) == int:
    print("Es un int")
elif type(dato) == float:
    print("Es un float")
elif type(dato) == str:
    print("Es un string")
#ejercicio 6--Escriba un programa que sume dos números enteros. Estos números deben ser ingresados por el usuario. (Use conversión detipos).
num1 = int(input("Ingrese el primer numero: "))
num2 = int(input("Ingrese el segundo numero: "))

suma = num1 + num2

print("La suma es ", suma)
#ejercicio 7-El primer piso de un edificio cambia con respecto al lugar del mundo donde estemos. El primer piso en USA es 1, pero en europa el primer piso es el 0. Entonces, se necesita construir un programa que dado un número entero de piso, me diga cual sería su equivalente en USA y su equivalente en europa.
piso = int(input("Ingrese el numero de piso: "))
europa = piso - 1
usa = piso + 1
print("Equivalente en USA:", usa)
print("Equivalente en Europa:", europa)
#ejercicio 8---Escriba una programa que eleve un número al cuadrado y al cubo (puede usar el operador multiplicación o potenciación).
numero22 = int(input("Ingrese un numero: "))

cuadrado = numero22 * numero22
cubo = numero22 * numero22 * numero22
print("Cuadrado:", cuadrado)
print("Cubo:", cubo)
#ejercicio 9--Escriba un programa que calcule el sueldo bruto de un trabajador contratado. Considere que se realizan descuentos por AFP y salud. Puede asumir que el descuento de AFP corresponde a un 10% y en salud corresponde al 7% (fonasa).
sueldo_bruto = int(input("Ingrese sueldo bruto: "))

afp = sueldo_bruto * 0.10
salud = sueldo_bruto * 0.07
descuentos = afp + salud
sueldo_liquido = sueldo_bruto - descuentos
print("Descuento AFP:", afp)
print("Descuento Salud:", salud)
print("Sueldo liquido:", sueldo_liquido)
#ejercicio 10----Suponga que está en el gimnasio, y va a levantar pesas. El coach del gimnasio le pidió ir a buscar unas pesas de 22.5 kilos. Pero, el gimnasio no cuenta con pesas en kilos, sólo en libras. Escriba un conversor sencillo de kilos a libras para poder encontrar la pesa equivalente en libras. Puede asumir que 1 kilogramo ≈ 2.20462 libras.
kilos = float(input("Ingrese peso en kilos: "))
libras = kilos * 2.20462
print("Equivalente en libras:", libras)