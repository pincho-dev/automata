import sys

def parse_config(archivo):
    automata = {
        'estados': [],
        'alfabeto': [],
        'inicial': '',
        'finales': [],
        'transiciones': {}
    }

    with open(archivo) as f:
        lineas = f.readlines()

    leyendo_trans = False

    for linea in lineas:
        linea = linea.strip()
        if not linea:
            continue

        if linea.startswith('ESTADOS:'):
            automata['estados'] = linea.split(':')[1].strip().split(',')
        elif linea.startswith('ALFABETO:'):
            automata['alfabeto'] = linea.split(':')[1].strip().split(',')
        elif linea.startswith('INICIAL:'):
            automata['inicial'] = linea.split(':')[1].strip()
        elif linea.startswith('FINALES:'):
            automata['finales'] = linea.split(':')[1].strip().split(',')
        elif linea.startswith('TRANSICIONES:'):
            leyendo_trans = True
        elif leyendo_trans:
            estado, simbolo, siguiente = linea.split(',')
            automata['transiciones'][(estado, simbolo)] = siguiente

    return automata


def parse_cadenas(archivo):
    with open(archivo) as f:
        return [linea.strip() for linea in f if linea.strip()]


def simular(automata, cadena):
    estado = automata['inicial']

    for simbolo in cadena:
        clave = (estado, simbolo)
        if clave not in automata['transiciones']:
            return False
        estado = automata['transiciones'][clave]

    return estado in automata['finales']


def main():
    if len(sys.argv) != 3:
        print(f"Uso: python {sys.argv[0]} conf.txt cadenas.txt")
        sys.exit(1)

    automata = parse_config(sys.argv[1])
    cadenas = parse_cadenas(sys.argv[2])

    for cadena in cadenas:
        aceptada = simular(automata, cadena)
        resultado = "aceptada" if aceptada else "rechazada"
        print(f"{cadena}: {resultado}")


if __name__ == '__main__':
    main()
