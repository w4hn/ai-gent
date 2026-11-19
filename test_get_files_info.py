from functions.get_files_info import get_files_info

def test() -> None:
    result = get_files_info("calculator", ".")
    print("Result for the current directory:")
    print(result)
    print("")
    result = get_files_info("calculator", "pkg")
    print("Result for the 'pkg' directory:")
    print(result)
    print("")
    result = get_files_info("calculator", "/bin")
    print("Result for the '/bin' directory:")
    print(result)
    print("")
    result = get_files_info("calculator", "../")
    print("Result for the '../' directory:")
    print(result)
    print("")

if __name__ == "__main__":
    test()
