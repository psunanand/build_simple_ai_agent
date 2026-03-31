from functions.get_file_content import get_file_content

def test():
    print("Result for 'main.py':")
    print(get_file_content("calculator", "main.py"), end="\n\n")

    print("Result for 'pkg/calculator.py' directory:")
    print(get_file_content("calculator", "pkg/calculator.py"), end="\n\n")

    print("Result for '/bin/cat' directory:")
    print(get_file_content("calculator", "/bin/cat"), end="\n\n")

    print("Result for 'pkg/does_not_exist.py' directory:")
    print(get_file_content("calculator", "pkg/does_not_exist.py"), end="\n\n")


if __name__ == "__main__":
    test()
