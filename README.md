# Tarea AFD — Lenguajes de Programación y Transducción (PCIA5007-G02)

Simulador de Autómata Finito Determinista (AFD). Lee la definición del
autómata desde un archivo de configuración y prueba un conjunto de
cadenas contra él, indicando si cada una es aceptada o rechazada.

Corresponde al ejercicio 3.16 (pág. 152, Aho — *Compiladores: Principios,
Técnicas y Herramientas*).

## Integrantes

- Santiago Ortegón
- Juan Pablo Orjuela
- Julián David Beltrán

## Archivos

- `AFD.py` — el programa
- `conf.txt`, `conf_2.txt`, `conf_3.txt`, `conf_4.txt` — configuración de
  los 4 autómatas del ejercicio 3.16
- `cadenas.txt` — cadenas de prueba

## Cómo ejecutarlo

```bash
python3 AFD.py <archivo_config> <archivo_cadenas>
```

Ejemplo:

```bash
python3 AFD.py conf.txt cadenas.txt
```

## Formato del archivo de configuración

```
ESTADOS: q0,q1,q2
ALFABETO: a,b
INICIAL: q0
FINALES: q2
TRANSICIONES:
q0,a,q1
q0,b,q0
...
```

## Formato del archivo de cadenas

Una cadena por línea:

```
ababbab
ab
ba
```
