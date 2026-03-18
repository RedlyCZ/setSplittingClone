import sys
import subprocess
import gzip
import os

# Import the logic from our new file
from dimacs_builder import generate_dimacs

def solve_set_splitting():
    sets = []

    # 1. Read input
    for line in sys.stdin:
        if line.strip().lower() == 'fine':
            break
        
        if not line.strip():
            continue

        current_set = [int(x) for x in line.strip().split()]
        sets.append(current_set)

    # 2. Use the external builder to get the CNF string
    dimacs_content = generate_dimacs(sets)

    # 3. Handle the -p flag
    if len(sys.argv) > 1 and sys.argv[1] == '-p':
        print(dimacs_content, end='')
        return

    # 4. Save to gzip
    cnf_filename = "preprocessed.cnf.gz"
    with gzip.open(cnf_filename, 'wt', encoding='utf-8') as f_out:
        f_out.write(dimacs_content)

    # 5. Run the solver
    glucose_executable = os.path.join(os.path.dirname(__file__), 'glucose')

    result = subprocess.run([glucose_executable, '-model', '-verb=0', cnf_filename], capture_output=True, text=True, check=False)
    output = result.stdout.splitlines()
    
    # 6. Print results
    if len(output) >= 8 and output[7] == "s SATISFIABLE":
        for line in output[7:]:
            print(line)
    else:
        for line in output[6:]:
            print(line)

if __name__ == "__main__":
    solve_set_splitting()
