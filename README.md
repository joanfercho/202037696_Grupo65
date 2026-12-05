# 202037696_Grupo65

Sistema integrado de control para planta industrial, desarrollado en Python
para el curso **Lenguajes Interpretados (202037696)** de la UNAD.
Consolida los módulos del reto en un solo repositorio, versionado con Git
y normalizado bajo el estándar PEP 8.

## Integrantes y roles

| Integrante | Rol | Módulo aportado |
|------------|-----|-----------------|
| Joan Fernando Prieto Lebro | Líder de Integración | Tarea 2, 3 y 4 |
| Javier Orlando Santanilla Moncada | Auditor PEP 8 | Tarea 2, 3 y 4 |
| Jhonatan David Nova Ariza | Redactor Técnico | Tarea 2, 3 y 4 |
| Diego Tibaduiza | Revisor de Calidad | Tarea 1, 2 y 3 |

Roles: Líder de Integración, Auditor PEP 8, Redactor Técnico y Revisor de
Calidad, uno por integrante.

## Estructura del proyecto

```
202037696_Grupo65/
├── README.md
├── main.py
├── control/
│   ├── tarea2_autoclave.py
│   ├── tarea2_bombeo_hidroelectrico.py
│   ├── tarea2_control_iteraciones.py
│   └── tarea2_destiladora_bioetanol.py
├── diccionarios/
│   ├── tarea3_bme680.py
│   ├── tarea3_tuf2000m.py
│   ├── tarea3_SDM630.py
│   └── tarea3_MPU6050.py
├── optimizacion/
│   ├── tarea4_servomotores.py
│   ├── tarea4_sobrecorriente.py
│   └── tarea4_frecuencia_inversor.py
├── pruebas/
│   ├── tarea1_operadores_logicos.py
│   ├── test_main.py
│   ├── test_modulos_integrados.py
│   └── test_modulos_santanilla.py
└── docs/
    ├── convenciones_pep8.md
    └── auditoria_pep8.md
```

## Descripción de los módulos

- **control/tarea2_autoclave.py**: simula el control de temperatura de un
  autoclave de alimentos con el sensor MAX31855. Maneja las fases de
  calentamiento, estabilización, enfriamiento y parada de emergencia, con un
  límite de muestras para evitar ciclos infinitos.
- **diccionarios/tarea3_bme680.py**: mapa de registros del sensor BME680
  (I2C) en un diccionario anidado, con consulta segura mediante `.get()` y
  máximo de tres intentos.
- **optimizacion/tarea4_servomotores.py**: procesamiento de coordenadas de
  servomotores para brazos robóticos. La versión optimizada pasó de 6,6 ms a
  412 µs (16,02 veces más rápida) con los mismos resultados.
- **control/tarea2_bombeo_hidroelectrico.py**: lazo de control del nivel
  de un tanque de bombeo con sensor ultrasónico. Enciende la bomba bajo
  15 %, la apaga sobre 85 % y detiene el lazo ante una lectura de 0 % o
  100 % (falla del sensor), con un máximo de 30 ciclos.
- **control/tarea2_destiladora_bioetanol.py**: simulación del control de
  caudal de una destiladora de bioetanol, con validación de turbulencia y
  ajustes de válvulas según el caudal.
- **diccionarios/tarea3_tuf2000m.py**: mapa de registros Modbus del
  medidor ultrasónico TUF-2000M en un diccionario anidado, consulta con
  `.get()` y máximo de cinco consultas con resumen de exitosas y
  fallidas.
- **diccionarios/tarea3_MPU6050.py**: consulta segura del diccionario de
  registros del sensor MPU6050, con búsqueda por dirección o nombre de
  registro y máximo de cinco intentos fallidos.
- **optimizacion/tarea4_sobrecorriente.py**: alertas de sobrecorriente
  (umbral 25 A). La búsqueda lineal O(N) se reemplazó por un conjunto
  construido una sola vez, con consultas O(1) en promedio.
- **control/tarea2_control_iteraciones.py**: control de voltaje de un
  banco de baterías con límite de iteraciones: abre el fusible sobre
  30 V, activa el disipador desde 27.5 V, mantiene la flotación desde
  21 V y desconecta la carga por debajo.
- **diccionarios/tarea3_SDM630.py**: mapa de registros del medidor
  Eastron SDM630 (voltaje, corriente y frecuencia), con consulta por
  dirección o nombre mediante `.get()` y máximo de cinco intentos.
- **optimizacion/tarea4_frecuencia_inversor.py**: validación de la
  frecuencia de red (59.5 a 60.5 Hz) para inversores solares, con
  pruebas de límites, desfase y un historial de 4000 muestras.
- **pruebas/tarea1_operadores_logicos.py**: caso 5 de la Tarea 1,
  validación de seguridad con operadores lógicos.
- **main.py**: menú principal por fases (Fase 2 y Fase 3), con
  subopciones generadas a partir de los ejercicios registrados en cada fase.

## Requisitos

- Python 3.10 o superior
- No requiere librerías externas

## Cómo ejecutar

Desde la raíz del repositorio:

```
python main.py
```

Para agregar un ejercicio al menú, regístralo en `EJERCICIOS_POR_FASE`
en `main.py`, dentro de la fase correspondiente. El menú mostrará
automáticamente una subopción por cada ejercicio registrado.

## Estándar de código

Todo el código sigue PEP 8:

- Indentación de 4 espacios
- Nombres de variables y funciones en `snake_case`
- Constantes en MAYÚSCULAS
- Líneas de máximo 79 caracteres

Se puede verificar con:

```
pip install -r requirements-dev.txt
python -m flake8
python -m pytest
```

Las reglas del grupo están en `docs/convenciones_pep8.md` y el
resultado de la auditoría en `docs/auditoria_pep8.md`.

## Control de versiones

Cada integrante subió su módulo con sus propios commits. El historial de
aportes se puede consultar en **Insights → Contributors**.

## Contexto académico

Universidad Nacional Abierta y a Distancia (UNAD) - Escuela de Ciencias
Básicas, Tecnología e Ingeniería (ECBTI). Tarea 5: Proyecto en GitHub y
Artículo de Sustentación.
