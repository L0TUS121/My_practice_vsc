import random

class Tank:
    SPREAD = 20

    def __init__(self, model, ammo, fire_rate, r_bullet):
        self.model = model
        self.ammo = ammo
        self.fire_rate = fire_rate
        self.r_bullet = r_bullet
        self.k_bullet_fired = 0
        self.k_target_hit = 0
        self.task_done = False

    def fire(self, target_x, target_y):
        if self.ammo <= 0:
            self.task_done = False
            return False

        hit_x = target_x + random.randint(-self.SPREAD, self.SPREAD)
        hit_y = target_y + random.randint(-self.SPREAD, self.SPREAD)
        dist_sq = (hit_x - target_x) ** 2 + (hit_y - target_y) ** 2
        hit = dist_sq <= self.r_bullet ** 2

        if hit:
            self.k_target_hit += 1
            print(f"{self.model} hit the target at ({hit_x}, {hit_y})!")
        else:
            print(f"{self.model} missed the target at ({hit_x}, {hit_y}).")

        self.k_bullet_fired += 1
        self.ammo -= 1
        return hit

    def engage(self, target_x, target_y):
        while self.ammo > 0 and not self.task_done:
            if self.fire(target_x, target_y):
                self.task_done = True
        return self.task_done

    def print_stats(self):
        print(f"Model: {self.model}")
        print(f"Ammo: {self.ammo}")
        print(f"Fire Rate: {self.fire_rate}")
        print(f"Radius of Bullet: {self.r_bullet}")
        print(f"Shots Fired: {self.k_bullet_fired}")
        print(f"Hits: {self.k_target_hit}")
        print(f"Task Done: {'Yes' if self.task_done else 'No'}")