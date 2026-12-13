from collections import Counter

def assignment_prevalence_bounds(rows, codes):
    error = 'Affectations invalides / Invalid assignments / Asignaciones inválidas'
    if (not isinstance(rows, list) or len(rows) > 100000 or not isinstance(codes, list)
            or not codes or any(not isinstance(code, str) or not code for code in codes)):
        raise ValueError(error)
    allowed = set(codes)
    if len(allowed) != len(codes):
        raise ValueError(error)
    seen = set()
    known = Counter()
    positives = Counter()
    for row in rows:
        key = row.get('id')
        assignments = row.get('assigned')
        pending = row.get('review')
        if not isinstance(key, str) or not key or key in seen or type(pending) is not bool or not isinstance(assignments, dict):
            raise ValueError(error)
        seen.add(key)
        for code, value in assignments.items():
            if code not in allowed or type(value) not in (int, bool) or value not in (0, 1):
                raise ValueError(error)
            if not pending:
                known[code] += 1
                positives[code] += bool(value)
    output = []
    size = len(rows)
    for code in codes:
        positive = positives[code]
        unknown = size - known[code]
        output.append({
            'code': code, 'known_positive_assignments': positive,
            'known_negative_assignments': known[code] - positive,
            'unknown_assignments': unknown,
            'fraction_bounds': [positive / size, (positive + unknown) / size] if size else None,
        })
    return {'codes': output, 'population_prevalence_inferred': False, 'pending_rows_assumed_negative': False}
