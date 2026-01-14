from functions.get_file_content import get_file_content
from config import MAX_CHARS

def run_tests():
    print('get_file_content("calculator", "lorem.txt"):')
    result = get_file_content("calculator", "lorem.txt")
    print("Result for lorem.txt:")
    print(f"Length: {len(result)}")
    print("Ends with truncation message?", result.endswith(f'truncated at {MAX_CHARS} characters]'))
    print()

    print('get_file_content("calculator", "main.py"):')
    print("Result for main.py:")
    print(get_file_content("calculator", "main.py"))
    print()

    print('get_file_content("calculator", "pkg/calculator.py"):')
    print("Result for pkg/calculator.py:")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print()

    print('get_file_content("calculator", "/bin/cat"):')
    print("Result for /bin/cat:")
    print(get_file_content("calculator", "/bin/cat"))
    print()

    print('get_file_content("calculator", "pkg/does_not_exist.py"):')
    print("Result for pkg/does_not_exist.py:")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))
    print()

if __name__ == "__main__":
    run_tests()