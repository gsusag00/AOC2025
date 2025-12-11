pos: int = 50

def spin(value: str):
    global pos
    spin_val = int(value[1:])
    total_spin = spin_val % 100
    print(f"Real spin value {total_spin}")
    if(value[0] == 'R'):
        # Giramos a la derecha
        print("Right turn")
        pos += total_spin
        if(pos >=100):
            pos -= 100
    else :
        # Giramos a la izqda
        print("Left turn")
        pos -= total_spin
        if(pos < 0):
            pos += 100
    print(f"Position: {pos}")


def read_file():
    global pos
    count_zero = 0
    with open('./AOC01/input.txt','r') as file:
        for line in file:
            spin(line)
            if(pos == 0):
                count_zero += 1
    return count_zero


if __name__ == "__main__":
    print(f"Number of 0: {read_file()}")
    # # Asumimos que empezamos de 50
    # spin('R869')
    # spin('L47')
    # spin('R9')
    # spin('L625')