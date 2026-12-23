# Meeting in fives on 160 and 190 points

Every player takes part in every round. Each pair shares a group exactly four times. No group of five appears twice.

| Schedule | Rounds | Groups per round | Distinct groups | Pairs checked |
| --- | ---: | ---: | ---: | ---: |
| [160 players](rbibd_160_5_4.json) | 159 | 32 | 5,088 | 12,720 |
| [190 players](rbibd_190_5_4.json) | 189 | 38 | 7,182 | 17,955 |

The [proof and small starters](CERTIFICATE.md) describe two simple 1-rotational resolvable designs. Each schedule needs just one starting round. To get the next round, keep the highest label fixed and add one to every other label, wrapping back to zero.

## Reproduce the checks

From this directory, run the following with Python 3.10 or newer. Only the standard library is needed.

```sh
python -I -B -O independent_check.py
```

The [checker](independent_check.py) counts all pairs in each file and requires each round to be a partition. It also reads the printed lists, checks them against [recipe.json](recipe.json), verifies the difference counts and reconstructs both schedules in memory. It compares those arrays with the files and tests relabelings and 28 deliberately damaged inputs. The JSON format is an array of rounds, each an array of groups, each a list of five integers starting from label 0.

A separate [Lean file](Designs.lean) includes the construction data and checks the two existence statements without reading any JSON. Run `lean Designs.lean` with Lean 4.9.0. It uses `native_decide`, so the checks trust Lean's evaluator and compiler. The file prints the axioms used. The [checksums](SHA256SUMS.txt) cover the data, documentation and both checkers.

## Scope and credit

[Abel's Theorem 3.3](https://ajc.maths.uq.edu.au/pdf/37/ajc_v37_p141.pdf#page=5) lists four possible exceptions for index four. The other two, 135 and 195, have [schedules obtained by doubling index-two resolutions](https://github.com/cbnnexus/rbibd-block-size-five-index-two/tree/d50f407b5d24dde2db4abd41bea58e7184bf1b39). The spectrum allows repeated blocks. We make no claim of priority or external review.

Christopher Nelson · Multitude Observatory - Multipass AI LLC · [ORCID 0009-0008-1359-2574](https://orcid.org/0009-0008-1359-2574)

This is AI-generated research. Gemini found the constructions. GPT independently reconstructed and checked them and prepared this release.
