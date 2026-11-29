# Convenciones de estilo del grupo (PEP 8)

Documento del Auditor PEP 8. Todo el código del repositorio sigue estas
reglas para que el sistema se lea como si lo hubiera escrito una sola
persona. La configuración que las verifica está en `setup.cfg`.

## Reglas obligatorias

| Regla | Valor | Código flake8 |
|---|---|---|
| Indentación | 4 espacios, sin tabulaciones | E111, W191 |
| Longitud de línea de código | máximo 79 caracteres | E501 |
| Longitud de comentarios y docstrings | máximo 72 caracteres | W505 |
| Funciones, variables y argumentos | `snake_case` en minúsculas | N802, N803, N806 |
| Constantes de configuración | `MAYUSCULAS_CON_GUION_BAJO` | — |
| Líneas en blanco | 2 antes y después de cada función | E302, E305 |
| Una instrucción por línea | sin `:` ni `;` encadenados | E701, E702 |
| Comparaciones | `is None`; nunca `== True` | E711, E712 |
| Fin de archivo | una línea en blanco final | W292 |
| Documentación | docstring en cada módulo y función | — |

## Nombres de archivo

Cada módulo se nombra `tareaN_<sistema>.py` dentro de la carpeta de su
componente, por ejemplo `control/tarea2_autoclave.py`.

## Cómo auditar el repositorio

Desde la raíz del repositorio:

```bash
pip install -r requirements-dev.txt
flake8
python -m pytest
```

Si `flake8` no imprime nada, no hay faltas. Cada falta aparece con
archivo, línea, columna y código, por ejemplo
`main.py:39:23: W292 no newline at end of file`.

## Procedimiento del Auditor

1. Ejecutar `flake8` sobre `main` y guardar la salida.
2. Corregir las faltas en la rama `auditoria-pep8`, con un commit por
   tipo de corrección.
3. Volver a ejecutar `flake8` hasta obtener cero faltas.
4. Ejecutar las pruebas para confirmar que el comportamiento no cambió.
5. Abrir un pull request hacia `main`.
6. Registrar el antes y el después en `docs/auditoria_pep8.md`.
