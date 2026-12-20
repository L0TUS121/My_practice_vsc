import random

class Tank:
    model = None
    ammo = None
    fire_rate = None
    r_bullet = None
    k_bullet_fired = None
    k_bullet_left = None
    k_target_hit = None
    task_done = None

    def __init__ (self, model, ammo, fire_rate, r_bullet):
        self.model = model
        self.ammo = ammo
        self.fire_rate = fire_rate
        self.r_bullet = r_bullet
        self.k_bullet_fired = 0
        self.k_bullet_left = 0
        self.k_target_hit = 0
        self.task_done = False

    def fire(self, target_x, target_y):
        if self.ammo <= 0:
            print(f"{self.model} has no ammo left!")
            self.task_done = False
            return

        hit_x = random.randint(target_x - self.r_bullet, target_x + self.r_bullet)
        hit_y = random.randint(target_y - self.r_bullet, target_y + self.r_bullet)

        if (target_x - self.r_bullet <= hit_x <= target_x + self.r_bullet) and (target_y - self.r_bullet <= hit_y <= target_y + self.r_bullet):
            self.k_target_hit += 1
            print(f"{self.model} hit the target at ({hit_x}, {hit_y})!")
        else:
            print(f"{self.model} missed the target at ({hit_x}, {hit_y}).")

        self.k_bullet_fired += 1
        self.ammo -= 1