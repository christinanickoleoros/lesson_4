def print_kwargs(**kwargs):
    """Print all keyword arguments passed to the function."""
    for key, value in kwargs.items():
        print(f"{key} = {value}")

print_kwargs(first_name="Christina", last_name="Oros", course="COP2373", semester="Fall 2025")
