import platform
import os

def get_os_info():
    """
    Повертає назву, платформу та інформацію про випуск операційної системи.
    Використовує модулі platform та os.
    """
    name = os.name
    system = platform.system()
    release = platform.release()
    return f"{name}\n{system}\n{release}"