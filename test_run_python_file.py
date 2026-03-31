from functions.run_python_file import run_python_file

def test():
    print(run_python_file("calculator", "main.py"), end="\n\n")

    print(run_python_file("calculator", "main.py", ["3 + 5"]), end="\n\n")

    print(run_python_file("calculator", "tests.py"), end="\n\n")

    print(run_python_file("calculator", "../main.py"), end="\n\n")

    print(run_python_file("calculator", "nonexistent.py"), end="\n\n")

    print(run_python_file("calculator", "lorem.txt"), end="\n\n")


if __name__ == "__main__":
    test()
