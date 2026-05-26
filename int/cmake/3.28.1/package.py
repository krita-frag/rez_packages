name = "cmake"
version = "3.28.1"
authors = ["Kitware"]
description = "Cross-platform, open-source build system generator"

requires = [
    "python-3.10+",
]

variants = [
    ["python-3.10"],
    ["python-3.11"],
    ["python-3.12"],
]

build_command = "python -m pip install cmake==3.28.1 --target {install_path}/python"

tools = [
    "cmake",
    "cmake3",
    "cpack",
    "ctest",
]

def commands():
    env.PATH.prepend("{root}/python/bin")
    env.PYTHONPATH.prepend("{root}/python")
