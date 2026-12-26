from operations import add, subtract
import sys

if __name__ == "__main__":
    operation, left, right = sys.argv[1:]
    print({"add": add, "subtract": subtract}[operation](int(left), int(right)))
