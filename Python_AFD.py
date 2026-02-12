import sys

states = {"q1", "q2", "q3"}

alphabet = {"0", "1"}

start_state = "q1"

accept_states = {"q2"}


transitions = {
    ("q1", "0"): "q2",
    ("q1", "1"): "q3",

    ("q2", "0"): "q2",
    ("q2", "1"): "q2",

    ("q3", "0"): "q3",
    ("q3", "1"): "q3",
}

#AFD
def simulate_afd(string):
    current_state = start_state

    for symbol in string:
        if symbol not in alphabet:
            return False

        if (current_state, symbol) not in transitions:
            return False

        current_state = transitions[(current_state, symbol)]

    return current_state in accept_states

def main():
    if len(sys.argv) != 2:
        print("Uso: python AFD.py Entrada.txt")
        return

    filename = sys.argv[1]

    try:
        with open(filename, "r") as file:
            for line in file:
                cadena = line.strip()

                if simulate_afd(cadena):
                    print("ACEPTA")
                else:
                    print("NO ACEPTA")

    except FileNotFoundError:
        print("Archivo no encontrado.")

if __name__ == "__main__":
    main()
