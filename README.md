# ¿Qué es un condicional?

Los **condicionales** son instrucciones que se le dan a un programa para que ejecute un bloque de código u otro si se cumplen determinados requisitos. De este modo el programa puede adaptarse a distintas situaciones e incluso responder ante usos o consultas inusuales.

El programa entiende cada condición como **verdadera o falsa**, y actúa según dicha evaluación.

----------------------


## Introducción

Los condicionales permiten que las plataformas puedan:

- **Ajustarse a la interacción del usuario**
- **Controlar requerimientos de los datos que se dan** (ej: longitud de contraseña)
- **Validar datos** (ej: teléfono, código postal)
- **Combinar múltiples condiciones** para operaciones complejas

Para evaluar la situacion se utilizan:
- **Operadores lógicos** → cuando hay que comprobar más de un requisito a la vez
- **Operadores de comparación** → cuando la condición es única

----------------------

## Tipos de Condicionales

### Los tres condicionales principales en Python son:

`if` ("Si") → Ejecuta el código si la condición es verdadera
`else` ("Si no") → Ejecuta el código si la condición del if es falsa
`elif` ("Si no, si") → Permite comprobar varias condiciones secuencialmente

----------------------

### Condicional `if`

Ejecuta trozo de código dentro de la condicion **solo si la condición es verdadera**.

```python
edad = 18
if edad < 18:
    print("No puedes beber alcohol.")
```
### Condicional `else`

Va después de un `if`. Utiliza el código si la condición del `if` es falsa.

```python
edad = 18
if edad < 18:
    print("No puedes beber alcohol.")
else:
    print("Puedes beber alcohol.")
```
### Condicional `elif`

Se utiliza cuando hay varias condiciones que comprobar antes de decidir.

```python
edad = 18
if edad > 18:
    print("Puedes beber alcohol.")
elif edad == 18:
    print("Como acabas de cumplir la mayoría de edad, puedes beber alcohol.")
else:
    print("No puedes beber alcohol.")
```

----------------------
## Operadores de Comparación

Su función es comparar dos valores (números, texto, etc.) y devolver un resultado booleano: True (verdadero) o False (falso), lo cual permite que el condicional decida si ejecutar el código o no.

### == (Igual a):
Comprueba si dos valores son iguales.</br>
Ej: 5 == 5 → True

### != (Diferente de):
Comprueba si dos valores son distintos.</br>
Ej: 5 != 3 → True

### \> (Mayor que):
Comprueba si el valor de la izquierda es mayor que el de la derecha.</br>
Ej: 5 > 3 → True

### < (Menor que):
Comprueba si el valor de la izquierda es menor que el de la derecha.</br>
Ej: 3 < 5 → True

### \>= (Mayor o igual que):
Comprueba si es mayor o exactamente igual.</br>
Ej: 5 >= 5 → True

### <= (Menor o igual que):
Comprueba si es menor o exactamente igual.</br>
Ej: 3 <= 5 → True

----------------------

## Condicionales Anidados
### ¿Qué son los condicionales anidados?

Son el resultado de introducir un condicional dentro de otro, ej:

```python
edad = 25
tiene_entrada = True

if tiene_entrada:
    if edad >= 18:
        print("Puedes entrar al concierto.")
    else:
        print("Eres menor de edad, no puedes entrar.")
else:
    print("No tienes entrada, no puedes entrar.")
```

A diferencia con el condicional el `elif` evalúa las condiciones alternativas al mismo nivel (si la anterior falló), mientras que un condicional anidado evalúa una nueva condición solo si la anterior fue verdadera, creando una dependencia jerárquica.

### Operadores logicos

Un operador lógico es un símbolo que permite combinar varias condiciones para evaluarlas como una sola, determinando si el resultado final es verdadero o falso según reglas como `and`,`or` o `not`, ej:

`and`: Ambas condiciones deben ser verdaderas para que el resultado sea verdadero.

```python
edad = 25
tiene_entrada = True

if edad >= 18 and tiene_entrada:
    print("Puedes entrar al concierto.")
else:
    print("No cumples todos los requisitos.")
```
`or` : Basta con que al menos una condición sea verdadera para que el resultado sea verdadero.


```python
dia = "Sábado"
es_festivo = False

if dia == "Sábado" or dia == "Domingo" or es_festivo:
    print("Hoy no se trabaja")
else:
    print("A trabajar.")
```

`not` : Da la vuelta al valor de la condición (si es verdadero pasa a falso, y viceversa).

```python
esta_lloviendo = False

if not esta_lloviendo:
    print("Vamos al parque.")
else:
    print("Nos quedamos en casa.")
```
</br>
</br>

----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------

</br>
</br>

# ¿Cuáles son los diferentes tipos de bucles en Python? ¿Por qué son útiles?

## Que son?
Los **bucles** son estructuras de control que permiten ejecutar un trozo de código múltiples veces.

**¿Por qué son útiles?**
*   **Automatización:** Evitan tener que escribir el mismo código una y otra vez manualmente.
*   **Eficiencia:** Permiten procesar grandes cantidades de datos (como listas o archivos) en segundos.
*   **Principio DRY (Don't Repeat Yourself):** Mantienen el código limpio, legible y fácil de mantener.

----------------------

## Tipos de Bucles en Python

Python ofrece principalmente dos tipos de bucles: el bucle `for` y el bucle `while`.

## 1. El bucle `for`
Se utiliza para iterar sobre una secuencia(como una lista, una tupla, un diccionario...). Es el más común cuando sabes de antes cuántas veces necesitas repetir una acción o cuando quieres recorrer elementos.

Componentes necesarios:
* La palabra clave for
* Una variable
* La palabra clave in
* Un iterable (lista, tupla, cadena, range(), etc.)
* El código a ejecutar repetidamente


**Sintaxis:**
```python
for variable in iterable:
    # Aqui el código que hay que ejecutar
```
↑ Aqui podemos observar como creamos una variable para utilizar en el for llamada "variable" y despues usar una variable ya creada fuera del for para usar su contenido"

- **Ejemplo simple:**
```python
for i in range(5): #rango de 5 numeros
    print(i)
# resultado: 0, 1, 2, 3, 4
```

- **Ejemplo con lista:**
```python
frutas = ["manzana", "platano", "fresa"]

for fruta in frutas:
    print(f"Me gusta el/la {fruta}")

# resultado: 
    # Me gusta el/la manzana
    # Me gusta el/la platano
    # Me gusta el/la fresa
```

- **Ejemplo con string:**
```python
for letra in "Python":
    print(letra)
# resultado: P, y, t, h, o, n
```
- **Ejemplo con diccionario:**</br>
↓ Pongamos este diccionario como ejemplo
```python
persona = {
    "nombre": "Jon",
    "edad": 27,
    "ciudad": "Galdakao"
}
```

Existen tres formas principales de iterar sobre un diccionario:

### Iterar sobre las llaves 
```python
for llave in persona:
    print(llave)

# resultado: nombre, edad, ciudad
```

### Iterar sobre los valores
```python
for valor in persona.values():
    print(valor)

# resultado: Jon, 27, Galdakao
```

### Iterar sobre llave y valor:

```python
for llave, valor in persona.items():
    print(f"{llave}: {valor}")

# resultado: 
    # nombre: Juan
    # edad: 30
    # ciudad: Madrid
```

## 2. El bucle `while`
 
Se ejecuta un bloque de código mientras una condición sea verdadera. Se usa cuando no sabes exactamente cuántas iteraciones se necesitan, sino que dependes de una condición lógica.

**Sintaxis:**
```python
while condicion:
    # Código a ejecutar
```
Ej: </br>
```python
contador = 1  # 1.Inicialización

while contador <= 5:  # 2.Condición
    print(f"Vuelta número {contador}")
    contador += 1     # 3.Actualización de contador

print("Bucle terminado")

#resultado:
    # Vuelta número 1
    # Vuelta número 2
    # Vuelta número 3
    # Vuelta número 4
    # Vuelta número 5
    # Bucle terminado
```
↑ Aqui el bucle sigue en activo hasta que el contador llegue al numero 5 sumandose 1 en cada vuelta. De mientras se siguen imprimiendo los numeros del contador.

Existe un gran peligro de que se cree **un bucle infinito** si la condicion impuesta nunca se cumple. Esto podria romper el programa.

Ej:
```python
while True:
    print("Esto se imprimirá para siempre")

    #resultado:
        #Esto se imprimirá para siempre
        #Esto se imprimirá para siempre
        #Esto se imprimirá para siempre
        # ...
```
↑ Aqui no hay nada que haga que el bucle pare, asi que el bucle seguira infinitamente imprimiendo ese texto.

Para que este tipo de cosas no ocurran hay diferentes formas de afrontar el problema.

### Control de Flujo en while

Se pueden usar palabras clave para gestionar estos problemas de bucles:

- `break`:
Sale del bucle inmediatamente, incluso si la condición sigue siendo True.

Ej:
```python
numero = 0
while numero < 10:
    if numero == 5:
        break  # Se para al llegar a 5
    print(numero)
    numero += 1
```

- `continue`:
Salta el resto del código de la iteración actual y vuelve a comprobar la condición.

Ej:
```python
numero = 0
while numero < 5:
    numero += 1
    if numero == 3:
        continue  # Salta la impresión cuando es 3
    print(numero)
# Salida: 1, 2, 4, 5 (el 3 no se imprime)
```

</br>
</br>

----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------

</br>
</br>

# ¿Qué es una lista por comprensión en Python?

Las **listas por comprensión** son una característica única de Python que permite crear listas de manera concisa y legible en una sola línea de código. Son una alternativa más compacta a los bucles `for` tradicionales cuando se trata de crear o transformar listas.

**¿Por qué son útiles?**
-   **Concisión:** Reducen ,por ejemplo, 3-4 líneas de código a una sola línea.
-   **Rendimiento:** Son más rápidas que los bucles `for` equivalentes.
-   **Legibilidad:** Expresan claramente la intención del código.
-   **Pythonico:** Siguen la filosofía de Python de escribir código limpio y elegante.

**Sintaxis:**
```python
variable = [nueva_expresion for elemento in iterable]
```
Ej:
```python
cuadrados = [numero ** 2 for numero in range(10)]
# Resultado: [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
```
↑ Aqui se ha hecho un bucle en el que se eleva al cuadrado cada numero del 0 al 9 en una sola linea.

### Con condicionales

```python
pares = [i for i in range(20) if i % 2 == 0]
# Resultado: [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]
```
↑ Aqui se puede observar que los condicionales tambien se pueden incluir en la misma linea de codigo. En este ejemplo conseguimos solamente los numeros pares en ese rango.

Tambien se puede inclusir el `else`:
```python
numeros = [1, 2, 3, 4, 5, 6]

# Etiquetar como par o impar
etiquetas = ["par" if n % 2 == 0 else "impar" for n in numeros]
# resultado: ['impar', 'par', 'impar', 'par', 'impar', 'par']
```

Se puede trabajar con diferentes tipos de datos, como por ejemplo:

- **Listas**:
```python
edades = [15, 22, 17, 30, 12, 45]

# Solo mayores de 18
mayores = [edad for edad in edades if edad >= 18]
# resultado: [22, 30, 45]
```
- **Diccionarios**
```python
persona = {"nombre": "Ana", "edad": 25, "ciudad": "Madrid"}

# Obtener solo los valores
valores = [valor for valor in persona.values()]
# resultado: ['Ana', 25, 'Madrid']
```
- **Strings**
```python
texto = "Python"

# Cada letra en una lista
letras = [letra for letra in texto]
# resultado: ['P', 'y', 't', 'h', 'o', 'n']
```

</br>
</br>

----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------

</br>
</br>

# ¿Qué es un argumento en Python?

Un **argumento** es un valor que se pasa a una función cuando se llama. Los argumentos permiten que las funciones trabajen con diferentes datos cada vez que se ejecutan.

**¿Por qué son importantes?**
*   **Reutilización:** Una misma función puede trabajar con diferentes datos.
*   **Flexibilidad:** Permite personalizar el comportamiento de las funciones.
*   **Modularidad:** Facilita la creación de código modular y mantenible.

## Diferencia: Parámetro vs Argumento

- **Parametro:** Variable definida en la declaración de la función</br>
Ej: `def saludar(nombre):`
- **Argumento:** Valor real pasado a la función al llamarla</br> 
Ej: `saludar("Jon")`

## Tipos de argumentos
Python soporta 5 tipos principales de argumentos:

- **Argumentos posicionales**: Se pasan en el orden definido por los parámetros.

```python
def sumar(a, b): #se pasan dos argumentos
    return a + b #se suman
resultado = sumar(5, 3)  # a=5, b=3
print(resultado)  # resultado = 8
```
- **Argumentos de palabra clave**: Se pasan especificando el nombre del parámetro, por lo que es indiferente en que orden se pase.

Ej:
```python
def presentar(nombre, edad, ciudad):
    print(f"{nombre}, {edad} años, de {ciudad}")

presentar(edad=27, ciudad="Galdakao", nombre="Jon") #se pasan en cualquier orden
# resultado: Jon, 27 años, de Galdakao
```

- **Argumentos por defecto**: Tienen un valor predeterminado si no se proporciona ninguno en el parentesis. 

Ej:
```python
def saludar(nombre, mensaje="Hola"):
    print(f"{mensaje}, {nombre}")

saludar("Jon")  # Usa el valor por defecto
# resultado: Hola, Jon

saludar("Mena", "Buenos días")  # Sobrescribe el valor del "Hola"
# resultado: Buenos días, Mena
```

- **Argumentos Variables Posicionales (\*args)**: Permiten pasar cualquier número de argumentos posicionales. Se reunen todos los datos desordenados dentro del argumento y los convierte en una tupla.

Ej:
```python
def sumar_todos(*args): #se añade el argumento con el *numeros 
    total = 0
    for n in args: #bucle para ir pasando todos los datos
        total += n #se le suman los numeros del argumento al "total"
    return total

print(sumar_todos(1, 2, 3, 4, 5))  #resultado de la suma: 15
```

- **Argumentos Variables de Palabra Clave (\*\*kwargs)**: Permiten pasar cualquier número de argumentos con nombre.

```python
def mostrar_info(**kwarg):
    for clave, valor in kwarg.items():
        print(f"{clave}: {valor}")

mostrar_info(nombre="Jon", edad=27, ciudad="Galdakao")

# resultado:
    # nombre: Jon
    # edad: Mena
    # ciudad: Galdakao
```

</br>
</br>

----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------

</br>
</br>


# ¿Qué es una función Lambda en Python?

Una **función Lambda** es una función pequeña y anónimasin nombre definida con la palabra clave `lambda`.

A diferencia de las funciones normales definidas con `def`, las lambdas están diseñadas para ser concisas y se usan en general cuando necesitas una función simple de una sola línea, a menudo como argumento para otras funciones. Lo malo es que una lambda solo puede tener una expresión. No puede tener múltiples líneas, bucles for, ni sentencias if/else complejas (aunque sí ternarios).

**¿Por qué son útiles?**
- **Rapidez:** Se escriben en una sola línea.
*   **Anónimas:** No necesitan un nombre, osea que son ideales para uso temporal.
*   **Precisión:** Reducen el "ruido" del código para operaciones matemáticas o lógicas simples.

**Sintaxis**:
```python
lambda argumentos: expresión
```

**Componentes**:</br>
- **lambda**: Palabra clave que indica el inicio de la función.
- **argumentos**: Parámetros de entrada (pueden ser varios, separados por comas).
- **" : "**: Separador entre argumentos y la expresión.
- **expresión**: Única operación que se ejecuta y cuyo resultado se devuelve automáticamente.


### Comparacion: Funcion tradicional y Lambda

FT: 
```python
def sumar(a, b):
    return a + b

resultado = sumar(5, 3)
print(resultado)  #resultado: 8
```

Lambda:
```python
sumar = lambda a, b: a + b

resultado = sumar(5, 3)
print(resultado)  # resultado: 8
```

↑ Aqui se puede apreciar la falta del `return` y de algunos componentes de una funcion comun como puede ser el `def` y aun asi la funcion lambda ofrece el mismo servicio ahorrando lineas y dando el mismo resultado.


</br>
</br>

----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------
----------------------

</br>
</br>

# ¿Qué es un paquete pip?

**pip** es el gestor de paquetes oficial de Python. Permite instalar, actualizar y gestionar librerías y dependencias externas que no vienen incluidas en la instalación estándar de Python. Analogicamente es como si `pip` fuese la play store de nuestro telefono para descargar aplicaciones.

**¿Qué es un "paquete"?**
Un paquete es una colección de código Python (módulos, funciones, clases) que otras personas han creado para resolver problemas específicos, como:
-   Trabajar con datos 
-   Crear aplicaciones web 
-   Hacer peticiones HTTP 
-   ...

## 🛠 Comandos Básicos de pip

```bash
pip --version
# o tambien:
python -m pip --version
```

###  Instalar un paquete

```bash
pip install nombre_paquete
```
Ej:

```bash
pip install requests
pip install numpy
```
### Instalar una versión específica

```bash
pip install nombre_paquete==versión
```

Ej:
```bash
pip install requests==2.28.0
```

### Actualizar un paquete

```bash
pip install --upgrade nombre_paquete
# o tambien
pip install -U nombre_paquete
```

Ej:
```bash
pip install --upgrade pip
```
### 5. Desinstalar un paquete

```bash
pip uninstall nombre_paquete
```
Ej:
```bash
pip uninstall requests
# Confirmar con: y (yes)
```
### Listar paquetes instalados
```bash
pip list
```
Resultado: 
```text
Package         Version
--------------- -------
requests        2.28.0
pandas          1.5.0
numpy           1.23.0
```
###  Buscar información de un paquete

```bash
pip show nombre_paquete
```
Ej:
```bash
pip list
```
Resultado:
```text
Name: requests
Version: 2.28.0
Summary: Python HTTP for Humans.
Home-page: https://requests.readthedocs.io
Author: Kenneth Reitz
License: Apache 2.0
Location: c:\python39\lib\site-packages
```