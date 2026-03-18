def generate_dimacs(sets):
    max_var = 0
    for s in sets:
        if s: # Protect against empty sets
            max_var_in_set = max(abs(x) for x in s)
            if max_var_in_set > max_var:
                max_var = max_var_in_set

    num_variables = max_var
    num_clauses = len(sets) * 2

    dimacs_lines = [f"p cnf {num_variables} {num_clauses}"]

    for s in sets:
        # Positive clause
        positive_clause = " ".join(map(str, s)) + " 0"
        dimacs_lines.append(positive_clause)

        # Negative clause
        negative_clause = " ".join(map(str, [-x for x in s])) + " 0"
        dimacs_lines.append(negative_clause)

    return "\n".join(dimacs_lines) + "\n"