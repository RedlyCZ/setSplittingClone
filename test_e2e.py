import subprocess
import sys
import os

def test_end_to_end():
    # 1. Test the possible set
    if os.path.exists('easy_possible.txt'):
        with open('easy_possible.txt', 'r') as f:
            input_data = f.read()
            
        result = subprocess.run(
            [sys.executable, 'set_splitting_SAT.py'],
            input=input_data,
            capture_output=True,
            text=True
        )
        
        if "SATISFIABLE" not in result.stdout:
            print("E2E Test FAILED on easy_possible.txt!")
            sys.exit(1)
            
    # 2. Test the impossible set
    if os.path.exists('easy_impossible.txt'):
        with open('easy_impossible.txt', 'r') as f:
            input_data_impossible = f.read()
            
        result_impossible = subprocess.run(
            [sys.executable, 'set_splitting_SAT.py'],
            input=input_data_impossible,
            capture_output=True,
            text=True
        )
        
        if "UNSATISFIABLE" not in result_impossible.stdout:
            print("E2E Test FAILED on easy_impossible.txt!")
            sys.exit(1)

    print("E2E Test PASSED!")

if __name__ == '__main__':
    test_end_to_end()