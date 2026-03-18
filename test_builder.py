import sys
from dimacs_builder import generate_dimacs

def test_generate_dimacs():
    # A simple test input
    sets = [[1, 2], [3]]
    
    # What the DIMACS format should look like for this input
    expected_output = (
        "p cnf 3 4\n"
        "1 2 0\n"
        "-1 -2 0\n"
        "3 0\n"
        "-3 0\n"
    )
    
    result = generate_dimacs(sets)
    
    if result != expected_output:
        print("Builder Test FAILED!")
        print(f"Expected:\n{expected_output}\nGot:\n{result}")
        sys.exit(1) # Tell Make the test failed
        
    print("Builder Test PASSED!")

if __name__ == '__main__':
    test_generate_dimacs()