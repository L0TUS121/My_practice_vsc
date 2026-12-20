import random
from tank import Tank

def main():
    tank1 = Tank("Leopard 2", 20, 5, 10)
    tank2 = Tank("T-90A", 14, 6, 8)
    tank3 = Tank("M1 Abrams", 10, 5, 3)

    targets = [(random.randint(0, 100), random.randint(0, 100)) for _ in range(5)]

    for target in targets:
        print(f"Target at {target}")
        tank1.engage(*target)
        tank2.engage(*target)
        tank3.engage(*target)

    tank1.print_stats()
    tank2.print_stats()
    tank3.print_stats()

if __name__ == "__main__":
    main()