# Informe de auditoría PEP 8

- Auditor: Javier Orlando Santanilla Moncada
- Herramientas: flake8 7.5.0 y pep8-naming 0.15.1
- Configuración: `setup.cfg` (79 caracteres de código, 72 de docstring)
- Rama auditada: `main` (commit `3f7c532`)

## Resultado inicial

`flake8` reportó 8 faltas en 5 archivos:

| Archivo | Línea | Código | Falta |
|---|---|---|---|
| `control/tarea2_autoclave.py` | 35 | W292 | sin salto de línea final |
| `diccionarios/tarea3_bme680.py` | 36 | W292 | sin salto de línea final |
| `main.py` | 39 | W292 | sin salto de línea final |
| `optimizacion/colab/tarea4_escenario5_joan_prieto.py` | 28 | E305 | 1 línea en blanco tras función; se esperan 2 |
| `optimizacion/colab/tarea4_escenario5_joan_prieto.py` | 39 | E305 | 1 línea en blanco tras función; se esperan 2 |
| `optimizacion/colab/tarea4_escenario5_joan_prieto.py` | 71 | W292 | sin salto de línea final |
| `optimizacion/tarea4_servomotores.py` | 28 | E501 | línea de 80 caracteres (máximo 79) |
| `optimizacion/tarea4_servomotores.py` | 29 | W292 | sin salto de línea final |

## Correcciones aplicadas

E501 en `optimizacion/tarea4_servomotores.py`. Antes:

```python
    print(f"¿Resultados iguales?: {resultado_original == resultado_optimizado}")
```

Después:

```python
    iguales = resultado_original == resultado_optimizado
    print(f"¿Resultados iguales?: {iguales}")
```

E305 en el script exportado de Colab: se agregó la segunda línea en
blanco después de cada función. W292: se agregó el salto de línea
final en los cinco archivos. Ninguna corrección cambia la lógica.

## Resultado final

`flake8` no reporta faltas (0 faltas).

## Observaciones sin código flake8

Estas mejoras no las detecta la herramienta y quedan para acordar con
el autor de cada módulo:

1. `control/tarea2_autoclave.py` usa los umbrales 130, 115 y 121 como
   números sueltos; conviene declararlos como constantes en mayúsculas.
2. El script de Colab define la misma lista dos veces con dos nombres
   (`angulos_eje_robot` y `ANGULOS_EJE_ROBOT`).
3. `procesar_coordenadas_servo()` del script de Colab no tiene
   docstring.
4. `requirements.txt`, `docs/resultados_cpu.md` y
   `pruebas/prueba_integracion.py` están vacíos.
5. El `.gitignore` original listaba tres archivos `.pyc` concretos; se
   cambió por patrones generales (`__pycache__/`, `*.py[cod]`).

## Segunda auditoría (commit `1f5b34c`, 5 de diciembre de 2026)

Después de integrar los módulos de Jhonatan David Nova Ariza y de Diego
Tibaduiza, `flake8` reportó 5 faltas:

| Archivo | Línea | Código | Falta |
|---|---|---|---|
| `control/tarea2_destiladora_bioetanol.py` | 3 | W505 | docstring de 75 caracteres |
| `control/tarea2_destiladora_bioetanol.py` | 8 | W505 | docstring de 75 caracteres |
| `diccionarios/tarea3_MPU6050.py` | 42 | W505 | comentario de 74 caracteres |
| `optimizacion/unit 4.py` | 34 | W292 | sin salto de línea final |
| `pruebas/tarea1_operadores_logicos.py` | 8 | E305 | 1 línea en blanco tras función |

### Correcciones

1. W505: docstrings y comentarios reescritos a 72 caracteres o menos,
   sin perder ninguna condición de operación.
2. W292 y E305: salto de línea final y dos líneas en blanco después de
   cada función.
3. `unit 4.py` se renombró a `tarea4_frecuencia_inversor.py`: el
   nombre anterior tenía un espacio, no seguía la convención
   `tareaN_<sistema>.py` y no se podía importar.
4. Las llamadas de prueba de `tarea4_frecuencia_inversor.py` y de
   `tarea1_operadores_logicos.py` quedaron bajo
   `if __name__ == "__main__"`, para que no se ejecuten al importar.
5. Umbrales como constantes en mayúsculas (`CAUDAL_TURBULENCIA`,
   `CAUDAL_MINIMO_OPTIMO`, `CAUDAL_MAXIMO_OPTIMO`, `MAX_INTENTOS`) y
   docstring en cada módulo y función revisados.
6. Finales de línea normalizados de CRLF a LF en los archivos subidos
   por la web.

### Resultado

`flake8` vuelve a 0 faltas y las 16 pruebas pasan (6 nuevas en
`pruebas/test_modulos_integrados.py`). Ninguna corrección cambia la
lógica de control ni el menú por fases definido por el Líder.

### Observaciones para los autores

1. `control/tarea2_control_iteraciones.py` usa 30, 27.5 y 21 como
   números sueltos y siempre imprime "Simulación finalizada
   correctamente", aun cuando se abre el fusible.
2. `diccionarios/tarea3_SDM630.py` guarda `max_intentos` como variable
   local; conviene una constante `MAX_INTENTOS` como en el MPU6050.
3. Los alias `ejecutar_control_iteraciones`, `simular_control_iteraciones`
   y `consultar_registro_sdm` no se usan en el repositorio.
