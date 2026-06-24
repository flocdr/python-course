# -*- coding: utf-8 -*-
"""Parte A — Fundamentos. Contenido (ES) de los modulos 00-08."""


def md(text):
    return ("md", text)


def code(src):
    return ("code", src)


def ex(enunciado, solucion):
    return ("ex", enunciado, solucion)


# --- 00 Bienvenida ----------------------------------------------------------
M00 = [
    md(
        "# 🐍 Bienvenida — Introducción a Python\n"
        "### Curso para principiantes — Eiffage\n\n"
        "¡Bienvenidos! En los próximos módulos vais a escribir vuestras primeras líneas de "
        "código. No hace falta saber nada de programación: iremos paso a paso.\n\n"
        "Todo funciona **en el navegador**: no hay que instalar nada. 🎉\n\n---"
    ),
    md(
        "## ¿Cómo funciona este documento?\n\n"
        "Esto es un *notebook*: una mezcla de texto (como este) y de **celdas de código** "
        "que podéis ejecutar.\n\n"
        "Para ejecutar una celda de código:\n"
        "- hacéis clic en ella, y\n"
        "- pulsáis el botón ▶️ de arriba, **o** las teclas `Mayús + Enter`.\n\n"
        "Probadlo con la celda de abajo 👇"
    ),
    code('print("¡Hola, mundo!")'),
    md(
        "¿Ha aparecido `¡Hola, mundo!` justo debajo? ¡Felicidades, acabáis de ejecutar "
        "vuestro primer programa!\n\n"
        "## 💾 Guardar vuestro trabajo\n\n"
        "Vuestros cambios se guardan automáticamente **en este navegador**. Para conservarlos "
        "de verdad (otro ordenador, copia de seguridad), descargad el notebook con "
        "`Archivo → Descargar`.\n\n"
        "## 🗺️ El programa\n\n"
        "**Parte A — Fundamentos:** consola, variables, operadores, decisiones y bucles, "
        "colecciones, funciones, clases, módulos.\n\n"
        "**Parte B — Python aplicado:** NumPy, Pandas, gráficos, simulación, machine "
        "learning, web scraping.\n\n"
        "Cada módulo tiene ejercicios 🔧 **Os toca** y un notebook de **soluciones**.\n\n"
        "➡️ Empezad por `01_consola.ipynb`."
    ),
]

# --- 01 Consola -------------------------------------------------------------
M01 = [
    md(
        "# 01 · Tus primeros comandos\n\n"
        "Antes de escribir programas largos, Python se puede usar como una **calculadora "
        "interactiva**. Cada celda de código es como una pequeña consola: escribes algo, "
        "lo ejecutas y ves el resultado al instante."
    ),
    md("## Python es una calculadora\n\nEjecutad y mirad el resultado:"),
    code("2 + 3"),
    code(
        "# Suma, resta, multiplicación y división\n"
        "print(10 + 5)\n"
        "print(10 - 5)\n"
        "print(10 * 5)\n"
        "print(10 / 5)"
    ),
    md(
        "Fijaos en una diferencia importante:\n"
        "- Si escribís **solo una expresión** (`2 + 3`), el notebook muestra su resultado.\n"
        "- `print(...)` **muestra** explícitamente lo que pongáis dentro. Es la forma de "
        "mostrar varias cosas en una misma celda."
    ),
    code(
        '# print() muestra texto si lo ponéis entre comillas\n'
        'print("¡Hola!")\n'
        'print("Estoy aprendiendo Python")'
    ),
    md("🔧 **Os toca:** calculad cuánto es `144` dividido entre `12`."),
    ex(
        "# Escribid vuestro cálculo aquí\n",
        "144 / 12",
    ),
    md("🔧 **Os toca:** mostrad con `print()` la frase *Estoy en Lima*."),
    ex(
        "# Vuestro código aquí\n",
        'print("Estoy en Lima")',
    ),
    md(
        "## 💡 Lo que habéis aprendido\n"
        "- Una celda muestra el resultado de la última expresión.\n"
        "- `print(...)` muestra lo que le pongáis dentro.\n"
        "- El texto va **siempre entre comillas**."
    ),
]

# --- 02 Variables y tipos ---------------------------------------------------
M02 = [
    md(
        "# 02 · Variables y tipos de datos\n\n"
        "Una **variable** es como una caja con un nombre, donde guardamos un valor para "
        "reutilizarlo más tarde."
    ),
    code(
        'nombre = "Ana"\n'
        "edad = 30\n\n"
        "print(nombre)\n"
        "print(edad)"
    ),
    md(
        "El signo `=` significa «guarda esto en la caja». A la izquierda va el nombre; a la "
        "derecha, el valor.\n\n"
        "Podemos combinar texto y variables de forma elegante con las **f-strings** (un texto "
        'que empieza por `f"`):'
    ),
    code(
        'nombre = "Ana"\n'
        "edad = 30\n\n"
        'print(f"{nombre} tiene {edad} años.")'
    ),
    md(
        "Lo que va entre llaves `{ }` se sustituye por el valor de la variable.\n\n"
        "🔧 **Os toca:** cread dos variables, `ciudad` y `pais`, y mostrad una frase con ellas."
    ),
    ex(
        "# Vuestro código aquí\n",
        'ciudad = "Lima"\n'
        'pais = "Perú"\n'
        'print(f"Vivo en {ciudad}, {pais}.")',
    ),
    md(
        "## Tipos de datos\n\n"
        "Python distingue varios tipos de información:\n"
        '- **texto** (str): `"hola"`, `"Eiffage"` → siempre entre comillas\n'
        "- **números enteros** (int): `42`, `2025`\n"
        "- **números decimales** (float): `3.14`, `19.99`\n"
        "- **verdadero / falso** (bool): `True`, `False`"
    ),
    code(
        'print(type("Eiffage"))\n'
        "print(type(42))\n"
        "print(type(3.14))\n"
        "print(type(True))"
    ),
    md(
        "⚠️ **Cuidado, un error muy frecuente:** `\"5\"` (con comillas) es **texto**, no un "
        "número. No es lo mismo:"
    ),
    code(
        "print(5 + 5)        # números: da 10\n"
        'print("5" + "5")    # texto: ¡los pega y da 55!'
    ),
    md(
        "## Pedir datos a la persona\n\n"
        "Con `input()` podemos pedirle algo a quien usa el programa. "
        "⚠️ `input()` siempre devuelve **texto**, aunque escribáis un número: para calcular "
        "hay que convertirlo con `int()` (entero) o `float()` (decimal)."
    ),
    code(
        'edad = input("¿Cuántos años tienes? ")\n'
        "edad = int(edad)   # convertimos el texto en número\n"
        'print(f"El año que viene tendrás {edad + 1} años.")'
    ),
    md("🔧 **Os toca:** pedid el nombre de una ciudad y mostrad «Me gustaría visitar ...»."),
    ex(
        "# Vuestro código aquí\n",
        'ciudad = input("¿Qué ciudad? ")\n'
        'print(f"Me gustaría visitar {ciudad}")',
    ),
    md(
        "## 💡 Lo que habéis aprendido\n"
        "- Una variable guarda un valor con `=`.\n"
        "- Las f-strings combinan texto y variables: `f\"... {variable} ...\"`.\n"
        "- Tipos: str, int, float, bool. `type()` os dice cuál es.\n"
        "- `input()` devuelve texto; convertid con `int()` o `float()` para calcular."
    ),
]

# --- 03 Operadores ----------------------------------------------------------
M03 = [
    md(
        "# 03 · Operadores y expresiones\n\n"
        "Ya habéis sumado y multiplicado. Veamos todos los operadores útiles."
    ),
    md("## Aritméticos"),
    code(
        "print(10 + 3)   # suma\n"
        "print(10 - 3)   # resta\n"
        "print(10 * 3)   # multiplicación\n"
        "print(10 / 3)   # división (da decimal)\n"
        "print(10 // 3)  # división entera (sin decimales)\n"
        "print(10 % 3)   # resto de la división\n"
        "print(10 ** 2)  # potencia (10 al cuadrado)"
    ),
    md(
        "El `%` (resto) es muy útil, por ejemplo para saber si un número es **par**: "
        "un número es par si `numero % 2` vale `0`."
    ),
    md("🔧 **Os toca:** calculad el resto de dividir `2025` entre `4`."),
    ex(
        "# Vuestro código aquí\n",
        "print(2025 % 4)",
    ),
    md(
        "## Comparación\n\n"
        "Comparan dos valores y devuelven `True` o `False`:\n"
        "`==` (igual), `!=` (distinto), `>`, `<`, `>=`, `<=`."
    ),
    code(
        "print(5 == 5)\n"
        "print(5 != 3)\n"
        "print(10 > 3)\n"
        "print(2 >= 5)"
    ),
    md(
        "⚠️ Ojo: `=` **asigna** un valor; `==` **compara**. Son cosas distintas.\n\n"
        "## Lógicos\n\n"
        "Combinan condiciones: `and` (y), `or` (o), `not` (no)."
    ),
    code(
        "edad = 25\n"
        "tiene_carnet = True\n\n"
        "print(edad >= 18 and tiene_carnet)\n"
        "print(edad < 18 or tiene_carnet)\n"
        "print(not tiene_carnet)"
    ),
    md("🔧 **Os toca:** comprobad si `100` es mayor que `50` **y** distinto de `100`."),
    ex(
        "# Vuestro código aquí\n",
        "print(100 > 50 and 100 != 100)",
    ),
    md(
        "## 💡 Lo que habéis aprendido\n"
        "- Aritméticos: `+ - * / // % **`.\n"
        "- Comparación: `== != > < >= <=` → dan `True`/`False`.\n"
        "- Lógicos: `and`, `or`, `not`.\n"
        "- `=` asigna, `==` compara."
    ),
]

# --- 04 Control -------------------------------------------------------------
M04 = [
    md(
        "# 04 · Decisiones y bucles\n\n"
        "Hasta ahora el programa hacía siempre lo mismo. Vamos a darle la capacidad de "
        "**decidir** y de **repetir**."
    ),
    md(
        "## Tomar decisiones: `if` / `elif` / `else`\n\n"
        "El programa reacciona según una condición."
    ),
    code(
        "edad = 20\n\n"
        "if edad >= 18:\n"
        '    print("Eres mayor de edad.")\n'
        "else:\n"
        '    print("Eres menor de edad.")'
    ),
    md(
        "Fijaos en dos detalles **imprescindibles**:\n"
        "- Los dos puntos `:` al final de la línea.\n"
        "- El **sangrado** (el hueco al principio de la línea de abajo). En Python ese hueco "
        "**no es decorativo**: indica qué instrucciones pertenecen al `if`. El notebook lo "
        "añade solo cuando pulsáis Enter después de los `:`.\n\n"
        "Con `elif` añadimos más casos:"
    ),
    code(
        "nota = 14\n\n"
        "if nota >= 16:\n"
        '    print("Muy bien")\n'
        "elif nota >= 10:\n"
        '    print("Aprobado")\n'
        "else:\n"
        '    print("Hay que repasar")'
    ),
    md(
        "🔧 **Os toca:** escribid un programa que diga «Hace calor» si la temperatura es "
        "mayor que 25, y «Hace fresco» en caso contrario."
    ),
    ex(
        "temperatura = 28\n# Vuestro código aquí\n",
        "temperatura = 28\n"
        "if temperatura > 25:\n"
        '    print("Hace calor")\n'
        "else:\n"
        '    print("Hace fresco")',
    ),
    md(
        "## Repetir: el bucle `for`\n\n"
        "Un **bucle** repite una acción. Con `range()` repetimos un número de veces:"
    ),
    code(
        "for numero in range(5):\n"
        '    print(f"Vuelta número {numero}")'
    ),
    md(
        "Leído en voz alta: «para cada `numero` en el rango de 0 a 4, muéstralo». "
        "Otra vez aparecen los `:` y el sangrado.\n\n"
        "## El bucle `while`\n\n"
        "`while` repite **mientras** se cumpla una condición:"
    ),
    code(
        "cuenta = 3\n"
        "while cuenta > 0:\n"
        '    print(f"Faltan {cuenta}...")\n'
        "    cuenta = cuenta - 1\n"
        'print("¡Despegue! 🚀")'
    ),
    md("🔧 **Os toca:** mostrad los números del 1 al 10 con un bucle `for`. *(Pista: `range(1, 11)`.)*"),
    ex(
        "# Vuestro código aquí\n",
        "for n in range(1, 11):\n    print(n)",
    ),
    md(
        "## 💡 Lo que habéis aprendido\n"
        "- `if` / `elif` / `else` para decidir.\n"
        "- Los `:` y el **sangrado** delimitan los bloques.\n"
        "- `for ... in range(...)` repite un número de veces.\n"
        "- `while` repite mientras se cumpla una condición."
    ),
]

# --- 05 Colecciones ---------------------------------------------------------
M05 = [
    md(
        "# 05 · Colecciones\n\n"
        "Hasta ahora cada variable guardaba **un** valor. Las colecciones guardan **varios**."
    ),
    md(
        "## Listas\n\n"
        "Una **lista** guarda varios valores en orden, entre corchetes `[ ]`."
    ),
    code(
        'materiales = ["cemento", "arena", "grava", "agua"]\n'
        "print(materiales)"
    ),
    md(
        "Accedemos a cada elemento por su **posición**. ⚠️ ¡Se empieza a contar en **0**, "
        "no en 1!"
    ),
    code(
        'materiales = ["cemento", "arena", "grava", "agua"]\n\n'
        "print(materiales[0])    # el primero\n"
        "print(materiales[1])    # el segundo\n"
        "print(len(materiales))  # cuántos hay en total"
    ),
    md("Para añadir un elemento al final usamos `.append()`:"),
    code(
        'materiales = ["cemento", "arena"]\n'
        'materiales.append("grava")\n'
        "print(materiales)"
    ),
    md("Y para recorrerla, un bucle `for`:"),
    code(
        'materiales = ["cemento", "arena", "grava"]\n'
        "for material in materiales:\n"
        '    print(f"Necesitamos: {material}")'
    ),
    md("🔧 **Os toca:** cread una lista con tres ciudades y mostrad la segunda."),
    ex(
        "# Vuestro código aquí\n",
        'ciudades = ["Lima", "París", "Madrid"]\nprint(ciudades[1])',
    ),
    md(
        "## Diccionarios\n\n"
        "Un **diccionario** guarda pares **clave → valor**, entre llaves `{ }`. "
        "Es perfecto para describir algo con varias propiedades."
    ),
    code(
        "obra = {\n"
        '    "nombre": "Puente Norte",\n'
        '    "ciudad": "Lima",\n'
        '    "presupuesto": 1500000,\n'
        "}\n\n"
        'print(obra["ciudad"])\n'
        'print(obra["presupuesto"])'
    ),
    md("Accedemos a un valor por su **clave** (no por posición). Podemos añadir o cambiar:"),
    code(
        "obra = {\"nombre\": \"Puente Norte\"}\n"
        'obra["estado"] = "en curso"\n'
        "print(obra)"
    ),
    md("🔧 **Os toca:** cread un diccionario `persona` con `nombre` y `edad`, y mostrad la edad."),
    ex(
        "# Vuestro código aquí\n",
        'persona = {"nombre": "Ana", "edad": 30}\nprint(persona["edad"])',
    ),
    md(
        "## Tuplas y conjuntos (rápido)\n\n"
        "- Una **tupla** es como una lista pero **no se puede modificar**: `(8, 10)`. "
        "Útil para datos fijos (por ejemplo, unas coordenadas).\n"
        "- Un **conjunto** (`set`) guarda valores **sin duplicados**: `{1, 2, 2, 3}` → `{1, 2, 3}`."
    ),
    code(
        "coordenadas = (12, -77)   # tupla\n"
        "print(coordenadas[0])\n\n"
        "numeros = {1, 2, 2, 3, 3, 3}   # conjunto: elimina duplicados\n"
        "print(numeros)"
    ),
    md(
        "## 💡 Lo que habéis aprendido\n"
        "- **Lista** `[ ]`: varios valores en orden, acceso por posición (desde 0), `.append()`.\n"
        "- **Diccionario** `{ }`: pares clave → valor, acceso por clave.\n"
        "- **Tupla** `( )`: como una lista pero fija.\n"
        "- **Conjunto**: valores sin duplicados."
    ),
]

# --- 06 Funciones -----------------------------------------------------------
M06 = [
    md(
        "# 06 · Funciones\n\n"
        "Una **función** es un bloque de código con nombre que podemos reutilizar tantas "
        "veces como queramos. Evita repetir y ordena el programa."
    ),
    code(
        "def saludar(nombre):\n"
        '    print(f"¡Hola, {nombre}! Bienvenido/a.")\n\n'
        "# Ahora la usamos las veces que queramos:\n"
        'saludar("Ana")\n'
        'saludar("Luis")'
    ),
    md(
        "- `def` define la función.\n"
        "- `nombre` es un **argumento**: un dato que le pasamos.\n"
        "- De nuevo: los `:` y el sangrado delimitan el cuerpo de la función.\n\n"
        "Una función también puede **devolver** un resultado con `return`:"
    ),
    code(
        "def area_rectangulo(ancho, alto):\n"
        "    return ancho * alto\n\n"
        "resultado = area_rectangulo(5, 3)\n"
        'print(f"El área es {resultado} m².")'
    ),
    md(
        "Diferencia clave:\n"
        "- `print()` **muestra** algo en pantalla.\n"
        "- `return` **devuelve** un valor que podemos guardar en una variable y reutilizar."
    ),
    md("🔧 **Os toca:** escribid una función `doble(numero)` que devuelva el número multiplicado por 2."),
    ex(
        "# Vuestro código aquí\n",
        "def doble(numero):\n"
        "    return numero * 2\n\n"
        "print(doble(7))",
    ),
    md(
        "## 🏗️ Mini-proyecto: calcular un presupuesto\n\n"
        "Juntamos lo aprendido (listas, tuplas, bucles y funciones). Tenemos materiales con "
        "su precio y cantidad, y queremos el coste total de la obra."
    ),
    code(
        "def calcular_total(materiales):\n"
        "    total = 0\n"
        "    for nombre, precio, cantidad in materiales:\n"
        "        coste = precio * cantidad\n"
        "        total = total + coste\n"
        '        print(f"{nombre}: {cantidad} x {precio} € = {coste} €")\n'
        "    return total\n\n"
        "# Cada material: (nombre, precio por unidad, cantidad)\n"
        "materiales = [\n"
        '    ("cemento", 8, 10),\n'
        '    ("arena", 5, 20),\n'
        '    ("grava", 6, 15),\n'
        "]\n\n"
        "total = calcular_total(materiales)\n"
        'print("-" * 30)\n'
        'print(f"TOTAL: {total} €")'
    ),
    md(
        "🔧 **Os toca:** añadid un material nuevo a la lista de arriba y volved a ejecutar. "
        "¿Se actualiza el total automáticamente?"
    ),
    md(
        "## 💡 Lo que habéis aprendido\n"
        "- `def nombre(argumentos):` define una función.\n"
        "- `return` devuelve un valor; `print` solo muestra.\n"
        "- Las funciones evitan repetir código y lo organizan."
    ),
]

# --- 07 Clases y POO --------------------------------------------------------
M07 = [
    md(
        "# 07 · Clases y programación orientada a objetos\n\n"
        "A veces queremos agrupar **datos** y **acciones** que van juntos. Para eso sirven "
        "las **clases**: son moldes para crear **objetos**.\n\n"
        "Pensad en una clase `Material` como un molde, y en el cemento concreto de vuestra "
        "obra como un objeto creado con ese molde."
    ),
    code(
        "class Material:\n"
        "    def __init__(self, nombre, precio):\n"
        "        self.nombre = nombre      # atributo\n"
        "        self.precio = precio      # atributo\n\n"
        "    def coste(self, cantidad):    # método\n"
        "        return self.precio * cantidad\n\n"
        "# Creamos objetos a partir del molde:\n"
        'cemento = Material("cemento", 8)\n'
        "print(cemento.nombre)\n"
        "print(cemento.coste(10))"
    ),
    md(
        "Conceptos clave:\n"
        "- `class` define el molde.\n"
        "- `__init__` es el **constructor**: se ejecuta al crear el objeto.\n"
        "- `self` representa al objeto concreto.\n"
        "- Los **atributos** (`self.nombre`) son los datos; los **métodos** son funciones "
        "del objeto (`coste`)."
    ),
    md(
        "Podemos crear muchos objetos del mismo molde, cada uno con sus propios datos:"
    ),
    code(
        "class Material:\n"
        "    def __init__(self, nombre, precio):\n"
        "        self.nombre = nombre\n"
        "        self.precio = precio\n\n"
        "    def coste(self, cantidad):\n"
        "        return self.precio * cantidad\n\n"
        "materiales = [\n"
        '    Material("cemento", 8),\n'
        '    Material("arena", 5),\n'
        '    Material("grava", 6),\n'
        "]\n\n"
        "for m in materiales:\n"
        '    print(f"{m.nombre}: {m.coste(10)} € (por 10 unidades)")'
    ),
    md(
        "🔧 **Os toca:** cread una clase `Viga` con atributos `largo` y `ancho`, y un método "
        "`area()` que devuelva `largo * ancho`. Cread una viga de 5 x 2 y mostrad su área."
    ),
    ex(
        "# Vuestro código aquí\n",
        "class Viga:\n"
        "    def __init__(self, largo, ancho):\n"
        "        self.largo = largo\n"
        "        self.ancho = ancho\n\n"
        "    def area(self):\n"
        "        return self.largo * self.ancho\n\n"
        "viga = Viga(5, 2)\n"
        'print(f"Área: {viga.area()} m²")',
    ),
    md(
        "## 💡 Lo que habéis aprendido\n"
        "- Una **clase** es un molde; un **objeto** es algo creado con ese molde.\n"
        "- `__init__` inicializa los **atributos** (datos).\n"
        "- Los **métodos** son las acciones del objeto.\n"
        "- `self` se refiere al objeto concreto."
    ),
]

# --- 08 Modulos -------------------------------------------------------------
M08 = [
    md(
        "# 08 · Módulos y la biblioteca estándar\n\n"
        "No hay que programarlo todo desde cero: Python trae muchísimas herramientas listas "
        "para usar, agrupadas en **módulos**. Para usarlas, se **importan**."
    ),
    md("## `math` — funciones matemáticas"),
    code(
        "import math\n\n"
        "print(math.sqrt(16))    # raíz cuadrada\n"
        "print(math.pi)          # el número pi\n"
        "print(math.ceil(4.2))   # redondear hacia arriba\n"
        "print(math.floor(4.8))  # redondear hacia abajo"
    ),
    md(
        "También se puede importar solo lo que necesitamos, con `from ... import ...`:"
    ),
    code(
        "from math import sqrt, pi\n\n"
        "print(sqrt(25))\n"
        "print(pi)"
    ),
    md("## `random` — azar"),
    code(
        "import random\n\n"
        "print(random.randint(1, 6))            # un dado: número entre 1 y 6\n"
        'print(random.choice(["cara", "cruz"]))  # elige al azar de una lista'
    ),
    md("## `datetime` — fechas y horas"),
    code(
        "from datetime import date\n\n"
        "hoy = date.today()\n"
        'print(f"Hoy es {hoy}")\n'
        "print(hoy.year)"
    ),
    md(
        "🔧 **Os toca:** usad `random.randint` para simular la tirada de **dos** dados y "
        "mostrad la suma."
    ),
    ex(
        "# Vuestro código aquí\n",
        "import random\n"
        "d1 = random.randint(1, 6)\n"
        "d2 = random.randint(1, 6)\n"
        'print(f"{d1} + {d2} = {d1 + d2}")',
    ),
    md(
        "## ¿Y las demás bibliotecas?\n\n"
        "Además de la biblioteca estándar, existen miles de paquetes externos. En este "
        "navegador algunos se instalan al momento con `%pip install`. Los usaremos en la "
        "**Parte B**: NumPy, Pandas, Matplotlib, scikit-learn...\n\n"
        "## 💡 Lo que habéis aprendido\n"
        "- `import modulo` carga un módulo; se usa con `modulo.funcion()`.\n"
        "- `from modulo import algo` importa solo una parte.\n"
        "- `math`, `random`, `datetime` son parte de la biblioteca estándar.\n\n"
        "**¡Has terminado la Parte A! 🎉** Continúa con la Parte B (`09_numpy.ipynb`)."
    ),
]


MODULOS = {
    "00_bienvenida.ipynb": M00,
    "01_consola.ipynb": M01,
    "02_variables_tipos.ipynb": M02,
    "03_operadores.ipynb": M03,
    "04_control.ipynb": M04,
    "05_colecciones.ipynb": M05,
    "06_funciones.ipynb": M06,
    "07_clases_poo.ipynb": M07,
    "08_modulos.ipynb": M08,
}
