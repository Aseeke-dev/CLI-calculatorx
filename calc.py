import sys

def add(*args):
    print(f"Adding {args} together")
    return sum(args)

def sub(*args):
    print(f'Subtracting {args} from each other')
    result = args[0]
    for num in args[1:]:
        result -= num
    return result

def mult(*args):
    print(f'Multiplying {args} together')
    result = 1
    for num in args:
        result *= num
    return result

def div(*args):
    print(f'Dividing {args} from each other')
    result = args[0]
    for num in args[1:]:
        result /= num
    return result

def avg(*args):
    print(f'Calculating average of {args}')
    return sum(args) / len(args)

def root(x, n=2):
    print(f'Calculating the {n} root of {x}')
    return x ** (1/n)

def logarithm(x, base=10):
    import math
    print(f'Calculating logarithm of {x} with base {base}')
    return math.log(x, base)

def power(x, y):
    return x**y

COMMANDS = {'add': add, 'sub': sub, 'mult': mult, 'div': div, 'avg': avg, 'root': root, 'logarithm':logarithm, 'power': power}

def main():
    if len(sys.argv) < 4:
        print("Usage: add <num1> <num2> [<num3> ...]")
        return

    command = sys.argv[1]
    if command in COMMANDS:
        try:
            nums = [float(arg) for arg in sys.argv[2:]]
        except ValueError:
            print("The arguments must be numbers.")
            return

        result = COMMANDS[command](*nums)
        print(f"Result: {result}")
    else:
        print(f"Unknown command: {command}")
        print(f"Available commands: {', '.join(COMMANDS.keys())}")
if __name__ == "__main__":
    main()