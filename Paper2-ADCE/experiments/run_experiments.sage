# Canonical Paper 2 experiment runner.
# Execute from the repository root:
#   sage Paper2-ADCE/experiments/run_experiments.sage

load("Paper2-ADCE/model/matrices.sage")
load("Paper2-ADCE/model/scalar_openings.sage")
load("Paper2-ADCE/algorithms/image_aggregation.sage")
load("Paper2-ADCE/algorithms/direct_enumeration.sage")
from math import log

def entropy_h2(M, Q):
    if M == 0:
        return None
    if Q <= 0:
        raise ArithmeticError("Q must be positive whenever M is positive.")
    return log(float(M)^2 / float(Q), 2)

def run_canonical_experiments():
    rows = []
    for pair_index, (m, mp) in enumerate(MESSAGE_PAIRS, start=1):
        target = target_for_pair(m, mp)
        for name, T1, T2 in CONFIGURATIONS:
            p1 = parameters(m, T1)
            pp1 = parameters(mp, T1)
            p2 = parameters(m, T2)
            pp2 = parameters(mp, T2)

            hist1 = difference_histogram(p1[0], pp1[0])
            hist2 = difference_histogram(p2[1], pp2[1])

            image_stats = image_aggregation_stats(hist1, hist2, target)
            direct_stats = direct_enumeration_stats(hist1, hist2, target)
            if image_stats != direct_stats:
                raise AssertionError("Method mismatch at pair %s, config %s: %s != %s"
                                     % (pair_index, name, image_stats, direct_stats))
            M, Q, S, mu_max = direct_stats
            rows.append({
                "pair": pair_index,
                "message_1": "".join(map(str, m)),
                "message_2": "".join(map(str, mp)),
                "configuration": name,
                "parameters": (p1[0], pp1[0], p2[1], pp2[1]),
                "M": M, "Q": Q, "S": S, "mu_max": mu_max,
                "H2": entropy_h2(M, Q),
                "support1": len(hist1), "support2": len(hist2),
                "validation": "DIRECT_IMAGE_MATCH"
            })
    if len(rows) != 112:
        raise AssertionError("Expected 112 evaluations; got %s" % len(rows))
    return rows


def write_experiment_csv(rows, filename="experiment_data_reproduced.csv"):
    """Write all computed records, including support sizes computed in this run."""
    import csv
    fields = ["pair", "message_1", "message_2", "configuration", "parameters",
              "M", "Q", "S", "mu_max", "H2", "support1", "support2", "validation"]
    with open(filename, "w") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            item = dict(row)
            item["parameters"] = ",".join(map(str, row["parameters"]))
            writer.writerow(item)
    return filename

# Execute when this file is invoked by SageMath from the repository root.
_reproduced_rows = run_canonical_experiments()
_reproduced_file = write_experiment_csv(_reproduced_rows)
print("REPRODUCED %s experiment rows -> %s" % (len(_reproduced_rows), _reproduced_file))
