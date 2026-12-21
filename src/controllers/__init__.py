from pathlib import Path
from importlib import import_module
from fastapi import APIRouter

# import only route.

# take all files py from the current folder.
for file in Path(__file__).parent.glob('*.py'):

    # skip __init__ file (and other private file).
    if file.name.startswith('__'):
        continue

    # import current file.
    module = import_module(f'.{file.stem}', __name__)

    # filter only element who's is from APIRouter.
    element_searched = [v for v in vars(module).items() if isinstance(v[1], APIRouter)]

    # map as import.
    for v in element_searched:
        globals()[v[0]] = v[1]
