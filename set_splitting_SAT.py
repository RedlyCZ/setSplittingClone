import sys
import subprocess
import gzip
import os

def solve_set_splitting():
    sets = []
    max_var = 0

    for line in sys.stdin:
        if line.strip().lower() == 'fine':
            break
        
        if not line.strip():
            continue

        current_set = [int(x) for x in line.strip().split()]
        sets.append(current_set)

        max_var_in_set = max(abs(x) for x in current_set)
        if max_var_in_set > max_var:
            max_var = max_var_in_set

    num_variables = max_var
    num_clauses = len(sets) * 2

    dimacs_lines = [f"p cnf {num_variables} {num_clauses}"]

    for s in sets:
        positive_clause = " ".join(map(str, s)) + " 0"
        dimacs_lines.append(positive_clause)

        negative_clause = " ".join(map(str, [-x for x in s])) + " 0"
        dimacs_lines.append(negative_clause)

    dimacs_content = "\n".join(dimacs_lines) + "\n"

    if len(sys.argv) > 1 and sys.argv[1] == '-p':
            print(dimacs_content, end='')
            return

    cnf_filename = "preprocessed.cnf.gz"
    with gzip.open(cnf_filename, 'wt', encoding='utf-8') as f_out:
        f_out.write(dimacs_content)

    glucose_executable = os.path.join(os.path.dirname(__file__), 'glucose')

    result = subprocess.run([glucose_executable,'-model', '-verb=0', cnf_filename], capture_output=True, text=True, check=False)
    output=result.stdout.splitlines()
    if(len(output)>=8 and output[7]=="s SATISFIABLE"):
        for line in output[7:]:
            print(line)
    else:
        for line in output[6:]:
            print(line)

if __name__ == "__main__":
    solve_set_splitting()
