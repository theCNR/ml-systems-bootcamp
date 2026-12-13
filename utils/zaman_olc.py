import time
from functools import wraps


def zaman_olc(func):
    """Fonksiyonun çalışma süresini ölçüp yazdırır."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        baslangic = time.perf_counter()
        sonuc = func(*args, **kwargs)
        sure = time.perf_counter() - baslangic
        print(f"{func.__name__} {sure:.3f} saniye sürdü")
        return sonuc
    return wrapper
