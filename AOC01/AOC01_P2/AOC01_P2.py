# Example Global Initialization
pos: int = 50
clicks: int = 0

def spin(value: str):
    global pos, clicks # Must be here to modify them

    spin_val = int(value[1:])
    
    # 1. Initial Clicks from full 100-unit rotations
    clicks += spin_val // 100 
    total_spin = spin_val % 100
    
    if(value[0] == 'R'):
        # Giramos a la derecha
        pos += total_spin
        
        # Hacemos click al pasar por 0
        if(pos >= 100):
            pos -= 100
            clicks += 1
            
    else :
        # Giramos a la izqda
        if pos != 0 and (pos - total_spin) <= 0:
            # Hacemos click si caemos en 0 o si nos pasamos    
            clicks += 1
        pos -= total_spin
        if (pos < 0):
            # Si nos pasamos actualizamos la posicion
            pos += 100 
    
    print(f"Position: {pos}")
    print(f"Number of clicks: {clicks}")


def read_file():
    count_zero = 0
    with open('./AOC01/input.txt','r') as file:
        for line in file:
            spin(line)
            if(pos == 0):
                count_zero += 1
    return count_zero


if __name__ == "__main__":
    print(f"Number of 0: {read_file()}")
    print(f"Number of clicks: {clicks}")
    # Asumimos que empezamos de 50
    # spin('L50')
    # spin('L100')
    # spin('L50')