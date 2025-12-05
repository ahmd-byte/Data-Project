import functools
import time
from typing import Callable, Any, Generator

# --- 1. Advanced Decorators (Timing) ---
def timer(func: Callable) -> Callable:
    """Print the runtime of the decorated function."""
    @functools.wraps(func)
    def wrapper_timer(*args, **kwargs) -> Any:
        start_time = time.perf_counter()
        value = func(*args, **kwargs)
        end_time = time.perf_counter()
        run_time = end_time - start_time
        print(f"Finished {func.__name__!r} in {run_time:.4f} secs")
        return value
    return wrapper_timer

# --- 2. Context Managers (Custom) ---
class FileManager:
    def __init__(self, filename: str, mode: str):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_value, exc_traceback):
        if self.file:
            self.file.close()

# --- 3. Generators (Memory Efficiency) ---
def infinite_sequence() -> Generator[int, None, None]:
    num = 0
    while True:
        yield num
        num += 1

# --- Usage ---
@timer
def heavy_computation():
    # Simulating work
    sum(x * x for x in range(100_000))

if __name__ == "__main__":
    heavy_computation()
    
    # Using the generator
    gen = infinite_sequence()
    print(next(gen)) # 0
    print(next(gen)) # 1
