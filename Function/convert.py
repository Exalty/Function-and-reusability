def cek(from_what, to_what):
    if from_what not in ['f', 'F', 'c', 'C', 'k', 'K'] and to_what not in ['f', 'F', 'c', 'C', 'k', 'K']:
        return False
    else:
        if from_what == to_what:
            return False
        else:
            return True

def convert(value, from_what, to_what):
    value = float(value)
    if from_what == 'f' or from_what == 'F':
        if to_what == 'c' or to_what == 'C':
            return (value - 32) * 5/9
        elif to_what == 'k' or to_what == 'K':
            return (value - 32) * 5/9 + 273.15
    elif from_what == 'c' or from_what == 'C':
            if to_what == 'f' or to_what == 'F':
                return (value * 9/5) + 32
            elif to_what == 'k' or to_what == 'K':
                return value + 273.15
    elif from_what == 'k' or from_what == 'K':
            if to_what == 'c' or to_what == 'C':
                return value - 273.15
            elif to_what == 'f' or to_what == 'F':
                return (value - 273.15) * 9/5 + 32
            
def terus():
    jawab = input("apakah ingin lanjut (y/n)? ")
    if jawab == 'y' or jawab == 'Y':
        return False
    else:
        return True