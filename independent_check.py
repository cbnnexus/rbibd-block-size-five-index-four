"""Check the two designs directly and by independent regeneration. Python 3.10+."""
from collections import Counter
from copy import deepcopy
from itertools import combinations, permutations
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique_fields(items):
    require(len(dict(items)) == len(items), "duplicate JSON field")
    return dict(items)


def load(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)


def count(rounds, v, index=4, simple=True):
    """Use only the definition. Count occurrences before testing for repeats."""
    require(type(rounds) is list and 4 * len(rounds) == index * (v - 1), "round count")
    labels = list(range(v))
    pairs = Counter()
    blocks = Counter()
    classes = set()
    for r, row in enumerate(rounds):
        require(type(row) is list and 5 * len(row) == v, f"class size {r}")
        canonical = []
        for group in row:
            require(type(group) is list and len(group) == 5, f"block size {r}")
            require(all(type(x) is int and 0 <= x < v for x in group), f"label {r}")
            canonical.append(tuple(sorted(group)))
        require(sorted(x for b in canonical for x in b) == labels, f"partition {r}")
        for b in canonical:
            pairs.update(combinations(b, 2))
        blocks.update(canonical)
        classes.add(tuple(sorted(canonical)))

    for p in combinations(labels, 2):
        require(pairs[p] == index, f"pair {p} occurs {pairs[p]} times")
    require(len(pairs) == v * (v - 1) // 2, "pair count")
    require(sum(blocks.values()) * 5 == v * len(rounds), "block count")
    if simple:
        require(len(classes) == len(rounds), "duplicate round")
        require(all(c == 1 for c in blocks.values()), "duplicate block")
    return len(classes), len(blocks), len(pairs)


def regenerate(spec, v, w, powers, fixed, reps):
    m = v - 1
    fields = dict(v=v, m=m, k=5, index=4, inf=m,
                  multiplier=w, multiplier_order=len(powers))
    for key, value in fields.items():
        require(type(spec[key]) is int and spec[key] == value, key)
    require(spec["fixed_blocks"] == fixed and spec["orbit_reps"] == reps, "printed recipe")
    for b in fixed + reps + spec["fixed_blocks"] + spec["orbit_reps"]:
        require(all(type(x) is int and 0 <= x < m for x in b), "starter label")
    require(tuple(pow(w, i, m) for i in range(len(powers))) == powers and
            len(set(powers)) == len(powers) and pow(w, len(powers), m) == 1, "order")

    def act(b):
        return sorted(w * x % m for x in b)

    starter = []
    for i, b in enumerate(fixed + reps):
        orbit = [b]
        while act(orbit[-1]) != b:
            require(len(orbit) < len(powers), "orbit length")
            orbit.append(act(orbit[-1]))
        require(len(orbit) == (1 if i < len(fixed) else len(powers)), "orbit type")
        starter.extend(orbit)
    require([len(b) for b in starter] == [4] + [5] * (v // 5 - 1), "starter shape")
    require(sorted(x for b in starter for x in b) == list(range(m)), "starter coverage")
    differences = Counter((x - y) % m for b in starter for x, y in permutations(b, 2))
    require(differences == {d: 4 for d in range(1, m)}, "difference condition")
    starter[0] = starter[0] + [m]
    return [[[(x + s) % m if x != m else m for x in b] for b in starter]
            for s in range(m)]


def controls(schedule, v):
    # A global relabeling moving infinity, with point and round order reversed.
    count([[[v - 1 - x for x in b[::-1]] for b in row] for row in schedule[::-1]], v)
    a = deepcopy(schedule)
    a[0][0][0], a[0][1][0] = a[0][1][0], a[0][0][0]
    b = deepcopy(schedule)
    b[0][0], b[1][0] = b[1][0], b[0][0]
    tests = [(a, "pair "), (b, "partition"), (schedule[:-1], "round count"),
             (schedule[1:] + [schedule[1]], "pair ")]
    for replacement, error in [([1, 2, 3, 4], "block size"), ([], "block size"),
                               ([1, 1, 1, 1, 1], "partition")]:
        c = deepcopy(schedule)
        c[0][0] = replacement
        tests.append((c, error))
    for x in [False, True, 0.0, "0", -1, v, None]:
        c = deepcopy(schedule)
        group = next(g for g in c[0] if 0 in g)
        group[group.index(0)] = x
        tests.append((c, "label"))
    for damaged, expected in tests:
        try:
            count(damaged, v)
        except ValueError as exc:
            require(str(exc).startswith(expected), f"unexpected failure: {exc}")
        else:
            raise ValueError(f"missed damage: {expected}")
    return len(tests)


def main():
    doc = (HERE / "CERTIFICATE.md").read_text(encoding="utf-8")
    tables = re.findall(r"^\x60{3}text\n(\[.*?\])\n\x60{3}", doc, re.M | re.S)
    require(len(tables) == 4, "expected four lists of printed blocks")
    blocks = [[json.loads(line) for line in t.splitlines()] for t in tables]
    recipe = load(HERE / "recipe.json")
    for i, (v, w, powers, expected, twice) in enumerate([
        (160, 76, (1, 76, 52, 136), (159, 5088, 12720), 318),
        (190, 37, (1, 37, 46), (189, 7182, 17955), 189)
    ]):
        disk = load(HERE / f"rbibd_{v}_5_4.json")
        require(count(disk, v) == expected, "schedule totals")
        rebuilt = regenerate(recipe[str(v)], v, w, powers, *blocks[2*i:2*i+2])
        require(count(rebuilt, v) == expected and disk == rebuilt, "expansion mismatch")
        quads = Counter(q for row in disk for b in row for q in combinations(sorted(b), 4))
        require(Counter(quads.values()) == {1: 5*expected[1] - 2*twice, 2: twice},
                "four-subset distribution")
        n = controls(disk, v)
        print(f"PASS v={v}: {expected[0]} rounds, {expected[1]} distinct blocks, "
              f"{expected[2]} pairs x4, {twice} repeated four-subsets, "
              f"exact reconstruction, relabeling accepted, {n} corruptions rejected")


if __name__ == "__main__":
    main()
