# Verificación en Python de los ejercicios del taller 2 - Optimizacion - Avi Muñoz


# Ejercicio 1: Mezcla de fertilizantes
'''
# Paso 1: Importar la libreria (decido usar PulP, ya que es un problema lineal entero donde necesitamos maximizar la ganacia)
from pulp import LpMaximize, LpProblem, LpVariable, value, LpStatus

# Paso 2: Crear el problema (sabemos que necesitamos maximizar la ganancia)

mod = LpProblem("MezclaFertilizantes", sense=LpMaximize)

# Paso 3: Definir variables de decision
# x1 = toneladas fertilizante F1
# x2 = toneladas fertilizante F2

x1 = LpVariable("x1", lowBound=0)
x2 = LpVariable("x2", lowBound=0)

# Paso 4: Definir la funcion objetivo
# max Z = 180x1 + 220x2

mod += 180*x1 + 220*x2, "GananciaTotal"

# Paso 5: Definir las restricciones

mod += 3*x1 + 4*x2 <= 120, "CompuestoA"
mod += 2*x1 + 1*x2 <= 80, "CompuestoB"
mod += 5*x1 + 3*x2 <= 150, "CompuestoC"

# Paso 6: Resolver
mod.solve()

# Paso 7: Imprimir resultados
print (" = " * 45)
print("Resultado:")
print (" = " * 45)
print(f"Estado: {LpStatus[mod.status]}")
print ()
print(f"X1 = {value(x1):.2f} toneladas de fertilizante F1")
print(f"X2 = {value(x2):.2f} toneladas de fertilizante F2")
print(f"Ganancia maxima = ${value(mod.objective):.2f}")
print (" = " * 45)
'''

# Ejercicio 2: Producción semanal de una fábrica
'''
#Pasi 1: definir variables y una función que calcula la producción de sillas y mesas durante un número dado de semanas.
# Variables: s0 = producción inicial de sillas; m0 = producción inicial de mesas; semanas = número de semanas a simular


def prod_fabrica(s0, m0, sem):

    resultados = [(0, s0, m0)]
    
    s = s0
    m = m0
    
    for n in range(1, sem + 1):
        s_n = 0.6*s + 0.2*m + 40
        m_n = 0.1*s + 0.5*m + 20
        s = s_n
        m = m_n
        
        resultados.append((n, s, m))

    return resultados


# Paso 2: Calcular la producción de las semanas 1 y 2

datos = prod_fabrica(200, 80, 2)

# Paso 3: imprimir el resultado
print (" = " * 25)
print("Resultado:")
print (" = " * 25)
for semana, sillas, mesas in datos:
    print(f"Semana {semana}: Sillas = {sillas:.2f}, Mesas = {mesas:.2f}")
print (" = " * 25)
'''

# Ejercicio 3: Epidemia en una ciudad
'''
# Paso 1: Importar la libreria
import numpy as np
from scipy.integrate import solve_ivp

# Paso 2: Parámetros
b = 0.00003
g = 0.1

# Paso 3: Definir de la EDO
def modelo_sis(t, I):
    return b * (10000 - I[0]) * I[0] - g * I[0]

# Paso 4: Intervalo de tiempo (escogido como ejemplo), condición inicial y puntos donde quiero evaluar la solución (escogidos como ejemplo)
t_i = 0
t_f = 50
I0 = [50]
t_eval = np.linspace(t_i, t_f, 100) #el 100 son la cantidad de puntos en el intervalo de tiempo donde quiero evaluar la solución

# Paso 5: Resolver la EDO
sol = solve_ivp(modelo_sis, [t_i, t_f], I0, t_eval=t_eval)

# Paso 6: Imprimir algunos valores
print (" = " * 25)
print("Resultado:")
print (" = " * 25)
for i in range(0, len(sol.t), 10):
    print(f"t = {sol.t[i]:.2f} días, I(t) = {sol.y[0][i]:.2f} (infectados)")
print (" = " * 25)
'''

# Ejercicio 4: Modelo logístico de pesca
'''
#Paso 1: Definir una función que calcula la población anual de peces.

def mod_pesca(P0, r, K, H, años):
    P = [P0] #P0 es la población inicial

    for n in range(años):
        Pn = P[-1] #último elemento de la lista, es decir, la población actual
        P_1 = Pn + r*Pn*(1 - Pn/K) - H
        P.append(P_1)

    return P


# Paso 2: Parámetros
P0 = 400
r = 0.4
K = 1000
H = 80

# Paso 3: Como ejemplo, simular 10 años

P = mod_pesca(P0, r, K, H, 10)

# Paso 4: Imprimir resultados
print (" = " * 25)
print("Resultado:")
print (" = " * 25)
for i, p in enumerate(P):
    print(f"Año {i}: {p:.2f} peces")
print (" = " * 25)
'''