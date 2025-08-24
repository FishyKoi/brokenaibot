from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

def run_tests():
    working_dir = "calculator"

    print("=== Testing get_files_info ===")
    print(get_files_info(working_dir, "."))
    print(get_files_info(working_dir, "pkg"))
    print(get_files_info(working_dir, "../"))
    print()

    print("=== Testing get_file_content ===")
    print(get_file_content(working_dir, "lorem.txt"))
    print(get_file_content(working_dir, "main.py"))
    print(get_file_content(working_dir, "/bin/cat"))
    print(get_file_content(working_dir, "pkg/does_not_exist.py"))
    print()

    print("=== Testing write_file ===")
    print(write_file(working_dir, "lorem.txt", "wait, this isn't lorem ipsum"))
    print(write_file(working_dir, "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print(write_file(working_dir, "/tmp/temp.txt", "this should not be allowed"))
    print()

    print("=== Testing run_python_file ===")
    print(run_python_file(working_dir, "main.py"))
    print(run_python_file(working_dir, "main.py", ["3 + 5"]))
    print(run_python_file(working_dir, "tests.py"))
    print(run_python_file(working_dir, "../main.py"))
    print(run_python_file(working_dir, "nonexistent.py"))
    print()

    print("Ran 9 tests")

if __name__ == "__main__":
    run_tests()
