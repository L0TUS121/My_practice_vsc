import random
from tank import Tank

def main():
    tank1 = Tank("Leopard 2", 20, 5, 10)
    tank2 = Tank("T-90A", 14, 6, 8)
    tank3 = Tank("M1 Abrams", 10, 5, 3)

    targets = [(random.randint(0, 100), random.randint(0, 100)) for _ in range(5)]

    for target in targets:
        print(f"Target at {target}")
        tank1.fire(*target)
        tank2.fire(*target)
        tank3.fire(*target)

    print(f"{tank1.model} fired {tank1.k_bullet_fired} bullets, hit {tank1.k_target_hit} targets.")
    print(f"{tank2.model} fired {tank2.k_bullet_fired} bullets, hit {tank2.k_target_hit} targets.")
    print(f"{tank3.model} fired {tank3.k_bullet_fired} bullets, hit {tank3.k_target_hit} targets.")

if __name__ == "__main__":
    main()