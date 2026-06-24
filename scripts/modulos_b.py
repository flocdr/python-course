# -*- coding: utf-8 -*-
"""Parte B — Python aplicado. Contenido (ES) de los modulos 09-15.

Todo se ejecuta en el navegador (Pyodide). Los paquetes que no vienen de serie
se instalan con `%pip install ...`. Los datos se leen de `datos/` (sin red).
"""


def md(text):
    return ("md", text)


def code(src):
    return ("code", src)


def ex(enunciado, solucion):
    return ("ex", enunciado, solucion)


# --- 09 NumPy ---------------------------------------------------------------
M09 = [
    md(
        "# 09 · NumPy — cálculo con arrays\n\n"
        "**NumPy** es la biblioteca base del cálculo numérico en Python. Su idea central es "
        "el **array**: una lista de números sobre la que se opera de golpe, sin bucles, y "
        "mucho más rápido.\n\n"
        "> En este navegador NumPy ya está disponible: basta con importarlo."
    ),
    code(
        "import numpy as np   # 'np' es el apodo habitual\n\n"
        "alturas = np.array([2.5, 3.0, 2.8, 3.2, 2.9])\n"
        "print(alturas)\n"
        "print(type(alturas))"
    ),
    md(
        "## Operar sobre todo el array a la vez\n\n"
        "Esto es lo que hace especial a NumPy: una sola operación se aplica a **todos** los "
        "elementos (se llama *vectorización*)."
    ),
    code(
        "import numpy as np\n"
        "alturas = np.array([2.5, 3.0, 2.8, 3.2, 2.9])\n\n"
        "print(alturas * 2)        # el doble de cada altura\n"
        "print(alturas + 0.5)      # 0.5 más a cada una\n"
        "print(alturas > 2.9)      # ¿cuáles superan 2.9?"
    ),
    md("## Estadísticas rápidas"),
    code(
        "import numpy as np\n"
        "alturas = np.array([2.5, 3.0, 2.8, 3.2, 2.9])\n\n"
        'print(f"media:  {alturas.mean()}")\n'
        'print(f"máximo: {alturas.max()}")\n'
        'print(f"mínimo: {alturas.min()}")\n'
        'print(f"suma:   {alturas.sum()}")'
    ),
    md(
        "## Filtrar con condiciones\n\n"
        "Podemos quedarnos solo con los valores que cumplen una condición:"
    ),
    code(
        "import numpy as np\n"
        "alturas = np.array([2.5, 3.0, 2.8, 3.2, 2.9])\n\n"
        "altas = alturas[alturas > 2.9]\n"
        "print(altas)"
    ),
    md(
        "🔧 **Os toca:** cread un array con las cargas `[120, 340, 90, 510, 275]` (en kN) y "
        "mostrad la media y el valor máximo."
    ),
    ex(
        "import numpy as np\n# Vuestro código aquí\n",
        "import numpy as np\n"
        "cargas = np.array([120, 340, 90, 510, 275])\n"
        'print(f"media:  {cargas.mean()}")\n'
        'print(f"máximo: {cargas.max()}")',
    ),
    md(
        "## 💡 Lo que habéis aprendido\n"
        "- `np.array([...])` crea un array.\n"
        "- Las operaciones se aplican a **todo** el array a la vez (vectorización).\n"
        "- `.mean()`, `.max()`, `.min()`, `.sum()` para estadísticas.\n"
        "- `array[array > valor]` filtra por condición."
    ),
]

# --- 10 Pandas --------------------------------------------------------------
M10 = [
    md(
        "# 10 · Pandas — trabajar con tablas\n\n"
        "**Pandas** sirve para manejar datos en forma de **tabla** (como una hoja de cálculo). "
        "Su objeto central es el **DataFrame**.\n\n"
        "Vamos a leer un archivo real del curso: `datos/materiales.csv`."
    ),
    code(
        "import pandas as pd\n\n"
        'df = pd.read_csv("datos/materiales.csv")\n'
        "df"
    ),
    md(
        "## Mirar la tabla\n\n"
        "`.head()` muestra las primeras filas; `.columns` los nombres de columna; "
        "`.shape` el tamaño (filas, columnas)."
    ),
    code(
        "import pandas as pd\n"
        'df = pd.read_csv("datos/materiales.csv")\n\n'
        "print(df.shape)\n"
        "print(list(df.columns))\n"
        "df.head(3)"
    ),
    md(
        "## Resumen estadístico\n\n"
        "`.describe()` calcula de golpe media, mínimo, máximo, etc. de las columnas "
        "numéricas. `.dtypes` muestra el tipo de cada columna."
    ),
    code(
        "import pandas as pd\n"
        'df = pd.read_csv("datos/materiales.csv")\n\n'
        "print(df.dtypes)\n"
        "df.describe()"
    ),
    md(
        "## Seleccionar columnas y filas\n\n"
        "- Una columna: `df[\"material\"]`. Varias: `df[[\"material\", \"precio_unitario\"]]`.\n"
        "- Por etiqueta con `.loc`, por posición con `.iloc`."
    ),
    code(
        "import pandas as pd\n"
        'df = pd.read_csv("datos/materiales.csv")\n\n'
        "# varias columnas:\n"
        'print(df[["material", "precio_unitario"]].head(3))\n\n'
        "# .iloc[fila, columna] por posición (la primera fila):\n"
        "print(df.iloc[0])\n\n"
        "# .loc para filtrar y elegir columnas a la vez:\n"
        'df.loc[df["categoria"] == "arido", ["material", "cantidad"]]'
    ),
    md(
        "## Filtrar con varias condiciones\n\n"
        "Se combinan con `&` (y) y `|` (o). ⚠️ Cada condición **entre paréntesis**."
    ),
    code(
        "import pandas as pd\n"
        'df = pd.read_csv("datos/materiales.csv")\n\n'
        'caros_acabado = df[(df["categoria"] == "acabado") & (df["precio_unitario"] > 20)]\n'
        "caros_acabado"
    ),
    md(
        "## Crear una columna calculada y ordenar\n\n"
        "Calculemos el **coste** (`precio_unitario * cantidad`) y ordenemos de mayor a menor "
        "con `sort_values`:"
    ),
    code(
        "import pandas as pd\n"
        'df = pd.read_csv("datos/materiales.csv")\n\n'
        'df["coste"] = df["precio_unitario"] * df["cantidad"]\n'
        'df.sort_values("coste", ascending=False)[["material", "coste"]].head()'
    ),
    md(
        "## Agrupar y resumir\n\n"
        "`groupby` agrupa filas que comparten un valor. Con `.agg` pedimos **varios** "
        "resúmenes a la vez:"
    ),
    code(
        "import pandas as pd\n"
        'df = pd.read_csv("datos/materiales.csv")\n'
        'df["coste"] = df["precio_unitario"] * df["cantidad"]\n\n'
        "resumen = df.groupby(\"categoria\").agg(\n"
        '    n_materiales=("material", "count"),\n'
        '    coste_total=("coste", "sum"),\n'
        '    precio_medio=("precio_unitario", "mean"),\n'
        ")\n"
        "resumen"
    ),
    md(
        "Y `value_counts()` cuenta cuántas veces aparece cada valor de una columna:"
    ),
    code(
        "import pandas as pd\n"
        'df = pd.read_csv("datos/materiales.csv")\n'
        'df["categoria"].value_counts()'
    ),
    md(
        "## Datos faltantes\n\n"
        "En la vida real las tablas tienen huecos (`NaN`). `isna()` los detecta y `fillna()` "
        "los rellena. Lo simulamos borrando un precio:"
    ),
    code(
        "import pandas as pd\n"
        "import numpy as np\n"
        'df = pd.read_csv("datos/materiales.csv")\n\n'
        "df.loc[0, \"precio_unitario\"] = np.nan   # creamos un hueco\n"
        'print("¿Cuántos huecos por columna?")\n'
        "print(df.isna().sum())\n\n"
        "# rellenar con el precio medio:\n"
        'df["precio_unitario"] = df["precio_unitario"].fillna(df["precio_unitario"].mean())\n'
        'print("\\nDespués de rellenar:", df.isna().sum().sum(), "huecos")'
    ),
    md(
        "## Combinar dos tablas con `merge`\n\n"
        "A menudo la información está repartida en varias tablas. `merge` las une por una "
        "columna común. Aquí añadimos el responsable de cada categoría:"
    ),
    code(
        "import pandas as pd\n"
        'df = pd.read_csv("datos/materiales.csv")\n\n'
        "responsables = pd.DataFrame({\n"
        '    "categoria": ["arido", "acabado", "estructura"],\n'
        '    "responsable": ["Ana", "Luis", "Carmen"],\n'
        "})\n\n"
        'fusion = df.merge(responsables, on="categoria", how="left")\n'
        'fusion[["material", "categoria", "responsable"]].head(8)'
    ),
    md(
        "🔧 **Os toca:** mostrad, ordenados de mayor a menor coste, solo los materiales cuyo "
        "`coste` sea mayor que 5000 €."
    ),
    ex(
        "import pandas as pd\n"
        'df = pd.read_csv("datos/materiales.csv")\n'
        'df["coste"] = df["precio_unitario"] * df["cantidad"]\n'
        "# Vuestro código aquí\n",
        "import pandas as pd\n"
        'df = pd.read_csv("datos/materiales.csv")\n'
        'df["coste"] = df["precio_unitario"] * df["cantidad"]\n'
        'caros = df[df["coste"] > 5000].sort_values("coste", ascending=False)\n'
        "caros",
    ),
    md(
        "## 💡 Lo que habéis aprendido\n"
        "- Explorar: `.describe()`, `.dtypes`, `.value_counts()`.\n"
        "- Seleccionar: `df[[...]]`, `.loc` (etiqueta) y `.iloc` (posición).\n"
        "- Filtrar con varias condiciones: `(cond1) & (cond2)`.\n"
        "- Ordenar: `sort_values`. Columna calculada: `df[\"nueva\"] = ...`.\n"
        "- Resumir: `groupby(...).agg(...)`.\n"
        "- Huecos: `isna()`, `fillna()`. Unir tablas: `merge`."
    ),
]

# --- 11 Visualizacion -------------------------------------------------------
M11 = [
    md(
        "# 11 · Visualización de datos\n\n"
        "Un gráfico vale más que mil números. Usaremos **Matplotlib**, la biblioteca de "
        "gráficos más extendida, junto con Pandas."
    ),
    code(
        "import pandas as pd\n"
        "import matplotlib.pyplot as plt\n\n"
        'df = pd.read_csv("datos/materiales.csv")\n'
        'df["coste"] = df["precio_unitario"] * df["cantidad"]\n'
        "df.head()"
    ),
    md(
        "## Gráfico de barras (con personalización)\n\n"
        "Coste por material. De paso, vemos cómo poner color, rejilla y rotar las etiquetas:"
    ),
    code(
        "import pandas as pd\n"
        "import matplotlib.pyplot as plt\n"
        'df = pd.read_csv("datos/materiales.csv")\n'
        'df["coste"] = df["precio_unitario"] * df["cantidad"]\n\n'
        "plt.figure(figsize=(9, 4))\n"
        'plt.bar(df["material"], df["coste"], color="steelblue")\n'
        'plt.title("Coste por material")\n'
        'plt.ylabel("Coste (€)")\n'
        'plt.xticks(rotation=45, ha="right")\n'
        'plt.grid(axis="y", alpha=0.3)\n'
        "plt.tight_layout()\n"
        "plt.show()"
    ),
    md(
        "## Gráfico de líneas con marcadores y leyenda\n\n"
        "Las líneas sirven para mostrar una evolución. Simulamos el avance (%) de dos obras "
        "a lo largo de 6 meses:"
    ),
    code(
        "import matplotlib.pyplot as plt\n\n"
        "meses = [1, 2, 3, 4, 5, 6]\n"
        "obra_a = [5, 18, 30, 52, 70, 90]\n"
        "obra_b = [10, 22, 28, 40, 65, 80]\n\n"
        "plt.figure(figsize=(8, 4))\n"
        'plt.plot(meses, obra_a, marker="o", label="Puente Norte")\n'
        'plt.plot(meses, obra_b, marker="s", linestyle="--", label="Túnel Sur")\n'
        'plt.title("Avance de obra")\n'
        'plt.xlabel("Mes")\n'
        'plt.ylabel("Avance (%)")\n'
        "plt.legend()\n"
        "plt.grid(alpha=0.3)\n"
        "plt.show()"
    ),
    md("## Histograma\n\nDistribución de los precios unitarios:"),
    code(
        "import pandas as pd\n"
        "import matplotlib.pyplot as plt\n"
        'df = pd.read_csv("datos/materiales.csv")\n\n'
        "plt.figure(figsize=(7, 4))\n"
        'plt.hist(df["precio_unitario"], bins=8, edgecolor="black")\n'
        'plt.title("Distribución de precios unitarios")\n'
        'plt.xlabel("Precio (€)")\n'
        'plt.ylabel("Número de materiales")\n'
        "plt.show()"
    ),
    md("## Nube de puntos\n\n¿Hay relación entre cantidad y coste? El tamaño del punto = precio:"),
    code(
        "import pandas as pd\n"
        "import matplotlib.pyplot as plt\n"
        'df = pd.read_csv("datos/materiales.csv")\n'
        'df["coste"] = df["precio_unitario"] * df["cantidad"]\n\n'
        "plt.figure(figsize=(7, 4))\n"
        'plt.scatter(df["cantidad"], df["coste"],\n'
        '            s=df["precio_unitario"] * 3, alpha=0.6, color="darkorange")\n'
        'plt.title("Cantidad vs coste (tamaño = precio)")\n'
        'plt.xlabel("Cantidad")\n'
        'plt.ylabel("Coste (€)")\n'
        "plt.show()"
    ),
    md(
        "## Varias gráficas en una figura: `subplots`\n\n"
        "`plt.subplots` crea una rejilla de gráficos. Devuelve la figura y los ejes (`ax`), "
        "y dibujamos en cada `ax` por separado:"
    ),
    code(
        "import pandas as pd\n"
        "import matplotlib.pyplot as plt\n"
        'df = pd.read_csv("datos/materiales.csv")\n'
        'df["coste"] = df["precio_unitario"] * df["cantidad"]\n'
        'por_cat = df.groupby("categoria")["coste"].sum().sort_values()\n\n'
        "fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))\n\n"
        'ax1.barh(por_cat.index, por_cat.values, color="seagreen")\n'
        'ax1.set_title("Coste por categoría")\n'
        'ax1.set_xlabel("Coste (€)")\n\n'
        'ax2.pie(por_cat.values, labels=por_cat.index, autopct="%1.0f%%")\n'
        'ax2.set_title("Reparto del coste")\n\n'
        "fig.tight_layout()\n"
        "plt.show()"
    ),
    md(
        "## Guardar una figura\n\n"
        "Con `savefig` guardamos el gráfico como imagen (aquí, en el navegador). Después "
        "podéis descargarla desde el panel de archivos."
    ),
    code(
        "import pandas as pd\n"
        "import matplotlib.pyplot as plt\n"
        'df = pd.read_csv("datos/materiales.csv")\n'
        'df["coste"] = df["precio_unitario"] * df["cantidad"]\n\n'
        "plt.figure(figsize=(8, 4))\n"
        'plt.bar(df["material"], df["coste"], color="steelblue")\n'
        'plt.xticks(rotation=45, ha="right")\n'
        "plt.tight_layout()\n"
        'plt.savefig("coste_materiales.png", dpi=120)\n'
        'print("Guardado como coste_materiales.png")\n'
        "plt.show()"
    ),
    md(
        "🔧 **Os toca:** dibujad un gráfico de barras **horizontal** (`plt.barh`) del coste "
        "total por categoría, ordenado de menor a mayor."
    ),
    ex(
        "import pandas as pd\n"
        "import matplotlib.pyplot as plt\n"
        'df = pd.read_csv("datos/materiales.csv")\n'
        'df["coste"] = df["precio_unitario"] * df["cantidad"]\n'
        "# Vuestro código aquí\n",
        "import pandas as pd\n"
        "import matplotlib.pyplot as plt\n"
        'df = pd.read_csv("datos/materiales.csv")\n'
        'df["coste"] = df["precio_unitario"] * df["cantidad"]\n\n'
        'por_cat = df.groupby("categoria")["coste"].sum().sort_values()\n'
        "plt.barh(por_cat.index, por_cat.values)\n"
        'plt.xlabel("Coste (€)")\n'
        'plt.title("Coste por categoría")\n'
        "plt.tight_layout()\n"
        "plt.show()",
    ),
    md(
        "## 💡 Lo que habéis aprendido\n"
        "- Gráficos: `plt.bar` / `barh`, `plt.plot` (líneas), `plt.hist`, `plt.scatter`, `pie`.\n"
        "- Personalizar: `color`, `marker`, `linestyle`, `alpha`, `grid`, `legend`.\n"
        "- Varias gráficas: `fig, axes = plt.subplots(...)` y se dibuja en cada `ax`.\n"
        "- Guardar: `plt.savefig(\"archivo.png\")`.\n"
        "- Pandas también dibuja directamente con `.plot()`."
    ),
]

# --- 12 Simulacion ----------------------------------------------------------
M12 = [
    md(
        "# 12 · Simulación numérica\n\n"
        "En este módulo veremos dos enfoques muy usados en ingeniería:\n"
        "1. **Monte Carlo** — repetir un cálculo con valores al azar para ver la incertidumbre.\n"
        "2. **Solvers con SciPy** — resolver ecuaciones que no se pueden despejar a mano "
        "(sistemas lineales, ecuaciones no lineales, ecuaciones diferenciales).\n\n"
        "## Parte 1 · Método de Monte Carlo\n\n"
        "En ingeniería, muchos datos no son exactos: la resistencia de un material, una "
        "carga, una medida... varían. El **método de Monte Carlo** consiste en **repetir "
        "muchas veces** un cálculo con valores al azar para ver el abanico de resultados "
        "posibles.\n\n"
        "Lo aplicaremos a la **flecha** (deformación) de una viga apoyada:\n\n"
        "$$\\delta = \\dfrac{5\\,w\\,L^4}{384\\,E\\,I}$$\n\n"
        "donde `w` es la carga, `L` la longitud, `E` el módulo de elasticidad e `I` la inercia."
    ),
    code(
        "import numpy as np\n\n"
        "# Datos de la viga (unidades coherentes, SI)\n"
        "L = 6.0          # longitud (m)\n"
        "w = 5000.0       # carga repartida (N/m)\n"
        "I = 8e-5         # inercia (m^4)\n"
        "E_medio = 30e9   # módulo de elasticidad medio del hormigón (Pa)\n\n"
        "def flecha(E):\n"
        "    return (5 * w * L**4) / (384 * E * I)\n\n"
        "print(f\"Flecha con E medio: {flecha(E_medio)*1000:.2f} mm\")"
    ),
    md(
        "## Introducir la incertidumbre\n\n"
        "El módulo `E` del hormigón no es exacto: lo modelamos como una variable aleatoria "
        "alrededor de su media. Generamos 10 000 vigas «virtuales»:"
    ),
    code(
        "import numpy as np\n"
        "rng = np.random.default_rng(42)\n\n"
        "L, w, I = 6.0, 5000.0, 8e-5\n"
        "E_medio, E_desv = 30e9, 3e9   # media y desviación de E\n\n"
        "# 10 000 valores aleatorios de E (distribución normal)\n"
        "E = rng.normal(E_medio, E_desv, size=10000)\n\n"
        "flechas_mm = (5 * w * L**4) / (384 * E * I) * 1000   # en mm\n\n"
        'print(f"Flecha media:  {flechas_mm.mean():.2f} mm")\n'
        'print(f"Flecha máxima: {flechas_mm.max():.2f} mm")'
    ),
    md(
        "## ¿Cuál es la probabilidad de superar el límite?\n\n"
        "Una regla habitual limita la flecha a `L/300`. Calculamos qué fracción de las vigas "
        "simuladas lo superan:"
    ),
    code(
        "import numpy as np\n"
        "limite_mm = 6.0 / 300 * 1000   # L/300 en mm\n"
        'print(f"Límite admisible: {limite_mm:.2f} mm")\n\n'
        "supera = flechas_mm > limite_mm\n"
        'print(f"Probabilidad de superar el límite: {supera.mean()*100:.1f} %")'
    ),
    md("## Visualizar la distribución"),
    code(
        "import matplotlib.pyplot as plt\n\n"
        "plt.figure(figsize=(8, 4))\n"
        'plt.hist(flechas_mm, bins=40, edgecolor="black")\n'
        'plt.axvline(limite_mm, color="red", linestyle="--", label="límite L/300")\n'
        'plt.title("Distribución de la flecha (Monte Carlo)")\n'
        'plt.xlabel("Flecha (mm)")\n'
        'plt.ylabel("Frecuencia")\n'
        "plt.legend()\n"
        "plt.show()"
    ),
    md(
        "🔧 **Os toca:** repetid la simulación pero con una viga más larga (`L = 7` m). "
        "¿Sube o baja la probabilidad de superar el límite `L/300`?"
    ),
    ex(
        "import numpy as np\n"
        "rng = np.random.default_rng(0)\n"
        "# Vuestro código aquí (copiad y adaptad el cálculo de arriba con L = 7)\n",
        "import numpy as np\n"
        "rng = np.random.default_rng(0)\n"
        "L, w, I = 7.0, 5000.0, 8e-5\n"
        "E = rng.normal(30e9, 3e9, size=10000)\n"
        "flechas_mm = (5 * w * L**4) / (384 * E * I) * 1000\n"
        "limite_mm = L / 300 * 1000\n"
        "supera = flechas_mm > limite_mm\n"
        'print(f"Probabilidad: {supera.mean()*100:.1f} %")',
    ),
    md(
        "## Parte 2 · Solvers con SciPy\n\n"
        "**SciPy** es la caja de herramientas científica de Python. Trae *solvers*: "
        "algoritmos que resuelven ecuaciones por nosotros. Lo instalamos (puede tardar unos "
        "segundos):"
    ),
    code("%pip install scipy"),
    md(
        "### a) Sistema de ecuaciones lineales — `scipy.linalg.solve`\n\n"
        "Modelamos un edificio de 3 plantas como 3 muelles apilados (rigidez `k`). Bajo unas "
        "fuerzas horizontales `F`, los desplazamientos `u` cumplen `K · u = F`, donde `K` es "
        "la **matriz de rigidez**. En vez de despejar a mano, dejamos que SciPy lo resuelva:"
    ),
    code(
        "import numpy as np\n"
        "from scipy.linalg import solve\n\n"
        "k = 100.0   # rigidez de cada planta (kN/m)\n"
        "# Matriz de rigidez de 3 muelles en serie:\n"
        "K = np.array([\n"
        "    [2*k, -k,   0 ],\n"
        "    [-k,  2*k, -k ],\n"
        "    [ 0,  -k,   k ],\n"
        "])\n"
        "F = np.array([10.0, 10.0, 10.0])   # fuerza en cada planta (kN)\n\n"
        "u = solve(K, F)   # desplazamientos (m)\n"
        "for i, despl in enumerate(u, start=1):\n"
        '    print(f"Planta {i}: {despl*1000:.1f} mm")'
    ),
    md(
        "### b) Ecuación no lineal — `scipy.optimize.brentq`\n\n"
        "Un caso clásico de hidráulica: el **calado normal** `y` en un canal rectangular se "
        "obtiene de la fórmula de Manning\n\n"
        "$$Q = \\dfrac{1}{n}\\,(b\\,y)\\,\\left(\\dfrac{b\\,y}{b+2y}\\right)^{2/3}\\sqrt{S}$$\n\n"
        "No se puede despejar `y` a mano. Definimos `f(y) = caudal(y) - Q` y buscamos su raíz "
        "(el valor de `y` que la anula) con `brentq`:"
    ),
    code(
        "import numpy as np\n"
        "from scipy.optimize import brentq\n\n"
        "n = 0.013    # rugosidad (hormigón)\n"
        "b = 2.0      # ancho del canal (m)\n"
        "S = 0.001    # pendiente (m/m)\n"
        "Q = 3.0      # caudal objetivo (m^3/s)\n\n"
        "def desajuste(y):\n"
        "    A = b * y                 # área mojada\n"
        "    P = b + 2 * y             # perímetro mojado\n"
        "    R = A / P                 # radio hidráulico\n"
        "    caudal = (1 / n) * A * R**(2/3) * np.sqrt(S)\n"
        "    return caudal - Q\n\n"
        "# Buscamos la raíz entre 0.01 m y 5 m:\n"
        "y = brentq(desajuste, 0.01, 5.0)\n"
        'print(f"Calado normal: {y:.3f} m")'
    ),
    md(
        "### c) Ecuación diferencial — `scipy.integrate.solve_ivp`\n\n"
        "El **fraguado del hormigón** libera calor; una losa se enfría según la ley de "
        "Newton: `dT/dt = -k (T - T_amb)`. `solve_ivp` integra esta ecuación en el tiempo a "
        "partir de la temperatura inicial:"
    ),
    code(
        "import numpy as np\n"
        "import matplotlib.pyplot as plt\n"
        "from scipy.integrate import solve_ivp\n\n"
        "k = 0.08      # coeficiente de enfriamiento (1/h)\n"
        "T_amb = 18.0  # temperatura ambiente (°C)\n\n"
        "def enfriamiento(t, T):\n"
        "    return -k * (T - T_amb)\n\n"
        "# de t=0 a t=48 h, partiendo de 60 °C:\n"
        "t_eval = np.linspace(0, 48, 200)\n"
        "sol = solve_ivp(enfriamiento, [0, 48], [60.0], t_eval=t_eval)\n\n"
        "plt.figure(figsize=(8, 4))\n"
        'plt.plot(sol.t, sol.y[0], color="firebrick")\n'
        'plt.axhline(T_amb, color="gray", linestyle="--", label="ambiente")\n'
        'plt.title("Enfriamiento de la losa de hormigón")\n'
        'plt.xlabel("Tiempo (h)")\n'
        'plt.ylabel("Temperatura (°C)")\n'
        "plt.legend()\n"
        "plt.show()"
    ),
    md(
        "🔧 **Os toca:** usando `brentq`, calculad el calado del mismo canal pero para un "
        "caudal mayor, `Q = 6` m³/s. ¿El calado sube o baja?"
    ),
    ex(
        "import numpy as np\n"
        "from scipy.optimize import brentq\n"
        "# Vuestro código aquí (adaptad la función desajuste con Q = 6)\n",
        "import numpy as np\n"
        "from scipy.optimize import brentq\n\n"
        "n, b, S, Q = 0.013, 2.0, 0.001, 6.0\n\n"
        "def desajuste(y):\n"
        "    A = b * y\n"
        "    R = A / (b + 2 * y)\n"
        "    return (1 / n) * A * R**(2/3) * np.sqrt(S) - Q\n\n"
        "y = brentq(desajuste, 0.01, 5.0)\n"
        'print(f"Calado: {y:.3f} m")',
    ),
    md(
        "## 💡 Lo que habéis aprendido\n"
        "**Monte Carlo:**\n"
        "- Repetir un cálculo con valores aleatorios (`rng.normal`) para ver la dispersión.\n"
        "- `(condicion).mean()` da la **proporción** de casos que la cumplen (probabilidad).\n\n"
        "**Solvers de SciPy:**\n"
        "- `scipy.linalg.solve(K, F)` resuelve sistemas lineales `K·u = F`.\n"
        "- `scipy.optimize.brentq(f, a, b)` encuentra la raíz de una ecuación no lineal.\n"
        "- `scipy.integrate.solve_ivp(f, [t0, t1], [y0])` integra ecuaciones diferenciales.\n\n"
        "> Estos solvers son la base del cálculo en ingeniería: estructuras, hidráulica, "
        "térmica... Python os deja centraros en el problema, no en el algoritmo."
    ),
]

# --- 13 Machine Learning ----------------------------------------------------
M13 = [
    md(
        "# 13 · Introducción al Machine Learning 🌸\n\n"
        "El **machine learning** consiste en que un programa **aprenda** a partir de "
        "ejemplos, en vez de seguir reglas escritas a mano. Haremos el ejemplo más clásico "
        "de todos: **clasificar flores de iris (lirios)** según las medidas de sus pétalos "
        "y sépalos.\n\n"
        "Este conjunto de datos, *Iris*, es famosísimo y viene **incluido en scikit-learn**: "
        "no hay que descargar nada. Instalamos scikit-learn (puede tardar unos segundos):"
    ),
    code("%pip install scikit-learn"),
    md(
        "## 1. Cargar y mirar los datos\n\n"
        "Cargamos el conjunto directamente desde scikit-learn. Con `as_frame=True` lo "
        "recibimos como una tabla de Pandas, que ya sabemos manejar."
    ),
    code(
        "from sklearn.datasets import load_iris\n\n"
        "iris = load_iris(as_frame=True)\n"
        "df = iris.frame          # la tabla completa\n"
        'print("Especies:", list(iris.target_names))\n'
        "print(df.shape)\n"
        "df.head()"
    ),
    md(
        "Cada fila es una flor. Las 4 primeras columnas son medidas (en cm) del **sépalo** "
        "y del **pétalo**; la columna `target` es la especie, codificada como número "
        "(0, 1 o 2)."
    ),
    code(
        "# ¿Cuántas flores de cada especie?\n"
        'df["target"].value_counts()'
    ),
    md(
        "## 2. Separar las medidas (X) y lo que queremos predecir (y)\n\n"
        "- **X** = las 4 medidas de cada flor (las características).\n"
        "- **y** = la especie a predecir (0, 1 o 2)."
    ),
    code(
        "X = iris.data       # las 4 medidas (un DataFrame)\n"
        "y = iris.target     # la especie (0, 1, 2)\n"
        "print(list(X.columns))\n"
        "X.head()"
    ),
    md(
        "## 3. Entrenar y evaluar\n\n"
        "Dividimos en datos de **entrenamiento** (para aprender) y de **prueba** (para "
        "evaluar con ejemplos que el modelo no ha visto)."
    ),
    code(
        "from sklearn.model_selection import train_test_split\n"
        "from sklearn.tree import DecisionTreeClassifier\n"
        "from sklearn.metrics import accuracy_score\n\n"
        "X_train, X_test, y_train, y_test = train_test_split(\n"
        "    X, y, test_size=0.3, random_state=42\n"
        ")\n\n"
        "modelo = DecisionTreeClassifier(max_depth=3, random_state=42)\n"
        "modelo.fit(X_train, y_train)   # ¡aquí aprende!\n\n"
        "predicciones = modelo.predict(X_test)\n"
        "acierto = accuracy_score(y_test, predicciones)\n"
        'print(f"Acierto sobre datos nuevos: {acierto*100:.1f} %")'
    ),
    md(
        "## 4. Predecir una flor nueva\n\n"
        "Le damos las 4 medidas de una flor desconocida y el modelo adivina la especie. "
        "Construimos la fila con los mismos nombres de columna que aprendió el modelo:"
    ),
    code(
        "import pandas as pd\n\n"
        "# longitud y anchura de sépalo, longitud y anchura de pétalo (cm)\n"
        "nueva = pd.DataFrame([[5.1, 3.5, 1.4, 0.2]], columns=iris.feature_names)\n"
        "indice = modelo.predict(nueva)[0]\n"
        'print("Especie predicha:", iris.target_names[indice])'
    ),
    md(
        "🔧 **Os toca:** cambiad las medidas (por ejemplo unos pétalos grandes: "
        "`[6.5, 3.0, 5.5, 2.0]`) y ved qué especie predice el modelo."
    ),
    ex(
        "import pandas as pd\n# Vuestro código aquí\n",
        "import pandas as pd\n"
        "nueva = pd.DataFrame([[6.5, 3.0, 5.5, 2.0]], columns=iris.feature_names)\n"
        "indice = modelo.predict(nueva)[0]\n"
        'print("Especie predicha:", iris.target_names[indice])',
    ),
    md(
        "## 💡 Lo que habéis aprendido\n"
        "- scikit-learn trae conjuntos de datos reales listos (`load_iris`, `load_wine`...).\n"
        "- El modelo **aprende** de ejemplos (`fit`) y luego **predice** (`predict`).\n"
        "- Separar **entrenamiento** y **prueba** evita autoengañarse.\n"
        "- `accuracy_score` mide el porcentaje de aciertos.\n"
        "- Esto es solo la punta del iceberg: hay muchos modelos y técnicas."
    ),
]

# --- 14 Web scraping --------------------------------------------------------
M14 = [
    md(
        "# 14 · Web scraping con BeautifulSoup\n\n"
        "**Web scraping** es extraer datos de una página web. Una página es texto en formato "
        "**HTML**; **BeautifulSoup** nos ayuda a buscar dentro de ese texto.\n\n"
        "> ⚠️ En este navegador no podemos *descargar* páginas de internet (por seguridad). "
        "Por eso trabajaremos con una página de ejemplo incluida en el curso: "
        "`datos/ejemplo_obra.html`. La técnica es exactamente la misma.\n\n"
        "Instalamos BeautifulSoup:"
    ),
    code("%pip install beautifulsoup4"),
    md("## 1. Leer el archivo HTML"),
    code(
        'with open("datos/ejemplo_obra.html", encoding="utf-8") as f:\n'
        "    html = f.read()\n\n"
        "print(html[:300])   # las primeras líneas"
    ),
    md("## 2. Analizar el HTML con BeautifulSoup"),
    code(
        "from bs4 import BeautifulSoup\n\n"
        'sopa = BeautifulSoup(html, "html.parser")\n\n'
        "# El título de la página:\n"
        "print(sopa.h1.text)"
    ),
    md(
        "## 3. Buscar elementos\n\n"
        "`find` devuelve el primero; `find_all` devuelve todos. Busquemos los contactos "
        '(elementos con `class=\"contacto\"`):'
    ),
    code(
        "from bs4 import BeautifulSoup\n"
        'sopa = BeautifulSoup(html, "html.parser")\n\n'
        'contactos = sopa.find_all("li", class_="contacto")\n'
        "for c in contactos:\n"
        "    print(c.text)"
    ),
    md("## 4. Extraer una tabla a una lista de datos"),
    code(
        "from bs4 import BeautifulSoup\n"
        'sopa = BeautifulSoup(html, "html.parser")\n\n'
        'tabla = sopa.find("table", id="obras")\n'
        'filas = tabla.find("tbody").find_all("tr")\n\n'
        "obras = []\n"
        "for fila in filas:\n"
        '    celdas = [c.text for c in fila.find_all("td")]\n'
        "    obras.append(celdas)\n\n"
        "for o in obras:\n"
        "    print(o)"
    ),
    md("## 5. Pasarlo a un DataFrame de Pandas\n\nAsí ya podemos analizarlo como en el módulo 10:"),
    code(
        "import pandas as pd\n"
        "from bs4 import BeautifulSoup\n"
        'sopa = BeautifulSoup(html, "html.parser")\n\n'
        'encabezados = [th.text for th in sopa.find("thead").find_all("th")]\n'
        "filas = []\n"
        'for fila in sopa.find("tbody").find_all("tr"):\n'
        '    filas.append([c.text for c in fila.find_all("td")])\n\n'
        "df = pd.DataFrame(filas, columns=encabezados)\n"
        'df["Presupuesto"] = df["Presupuesto"].astype(int)\n'
        "df"
    ),
    md(
        "🔧 **Os toca:** del DataFrame `df`, mostrad solo las obras cuyo estado sea "
        '`"en curso"`.'
    ),
    ex(
        "# Vuestro código aquí (usad el df de arriba)\n",
        'en_curso = df[df["Estado"] == "en curso"]\nen_curso',
    ),
    md(
        "## 💡 Lo que habéis aprendido\n"
        "- El HTML es el texto que forma una página web.\n"
        "- `BeautifulSoup(html, \"html.parser\")` lo analiza.\n"
        "- `find` / `find_all` buscan elementos (por etiqueta, `id`, `class`).\n"
        "- `.text` extrae el texto; luego se puede pasar a un DataFrame.\n\n"
        "> Fuera del navegador, se usa la biblioteca `requests` para descargar la página "
        "antes de analizarla. Lo veréis en el módulo 15."
    ),
]

# --- 15 Proximos pasos (anexo) ----------------------------------------------
M15 = [
    md(
        "# 15 · Próximos pasos\n\n"
        "¡Enhorabuena por llegar hasta aquí! 🎉 Este curso ha funcionado entero en el "
        "navegador, sin instalar nada. Para seguir aprendiendo y hacer proyectos de verdad, "
        "lo natural es instalar Python en vuestro ordenador."
    ),
    md(
        "## 1. Instalar Python en local\n\n"
        "- Descargad Python desde **https://www.python.org/downloads/** (o usad **Anaconda**, "
        "que trae todo preparado para datos).\n"
        "- Instalad un editor: **Visual Studio Code** (https://code.visualstudio.com/) con la "
        "extensión oficial de Python.\n\n"
        "## 2. Entornos virtuales\n\n"
        "Cada proyecto debería tener su propio entorno, para no mezclar las bibliotecas:\n\n"
        "```bash\n"
        "python -m venv .venv\n"
        "source .venv/bin/activate    # en Windows: .venv\\Scripts\\activate\n"
        "pip install pandas matplotlib scikit-learn\n"
        "```\n\n"
        "## 3. Jupyter en local\n\n"
        "```bash\n"
        "pip install jupyterlab\n"
        "jupyter lab\n"
        "```"
    ),
    md(
        "## 4. Para ir más lejos (lo que el navegador no permitía)\n\n"
        "Algunas cosas necesitan un Python instalado de verdad:\n\n"
        "**Consumir una API real con `requests`:**\n\n"
        "```python\n"
        "import requests\n"
        'respuesta = requests.get("https://api.ejemplo.com/datos")\n'
        "datos = respuesta.json()\n"
        "print(datos)\n"
        "```\n\n"
        "**Crear vuestra propia API con FastAPI:**\n\n"
        "```python\n"
        "from fastapi import FastAPI\n"
        "app = FastAPI()\n\n"
        '@app.get("/hola")\n'
        "def hola():\n"
        '    return {"mensaje": "¡Hola desde mi API!"}\n'
        "```\n\n"
        "(Se lanza con `uvicorn archivo:app --reload`.)\n\n"
        "Estos temas quedan para una próxima sesión, ya en local."
    ),
    md(
        "## 5. Recursos en español\n\n"
        "- Tutorial oficial de Python: **https://docs.python.org/es/3/tutorial/**\n"
        "- Documentación de Pandas, Matplotlib y scikit-learn (en inglés, pero con muchos ejemplos).\n\n"
        "## 6. El mejor consejo\n\n"
        "**Practicad.** Coged un problema pequeño de vuestro día a día (un cálculo repetitivo, "
        "una tabla que tratáis a mano) e intentad resolverlo con Python. Se aprende haciendo. 💪"
    ),
]


MODULOS = {
    "09_numpy.ipynb": M09,
    "10_pandas.ipynb": M10,
    "11_visualizacion.ipynb": M11,
    "12_simulacion.ipynb": M12,
    "13_machine_learning.ipynb": M13,
    "14_web_scraping.ipynb": M14,
    "15_proximos_pasos.ipynb": M15,
}
