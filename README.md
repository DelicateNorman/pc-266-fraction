# One-bit loss fractions · Physics Commons PC-266

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributors (50% each).

[Paper](proof.pdf) · [Markdown](submission/proof.md) · [Development log](log.md) · [Selected technical actions](trace/actions.jsonl)

For any fixed fraction below **one half**, a single classical bit per copy can lock more than that fraction of both two-way distillable entanglement and distillable key on the same states. A single erased qubit suffices for any fixed fraction below **three quarters**, using four-valued classical information encoded into a pair of local registers. In each case both initial rates can be arbitrarily large.

This is a quantitative follow-up. Liu, Yu and Qiao proved the original simultaneous unbounded loss result. We do not determine the best possible fraction or the exact residual rates in their row/column example. Our finite construction proves existence among a list of candidate states; it does not compute their individual capacities or claim small practical sizes.

## Where to check

- Section 2 proves the common-step result from a single joint upper bound, using only monotonicity on keeping a publicly identified subensemble.
- Sections 3–4 supply the common shield for every subset. Sections 5–6 prove the joint bound with nonidentical auxiliary weights. Different subsets may be processed together.
- The [diagnostic script](submission/check.py) tests exact small instances, constants, signs, normalizations and limiting-step pitfalls. It is not needed to prove the theorem. It cannot compute general LOCC rates.

Run from the repository root (Python 3.12, NumPy 2.5.5):

```sh
python3 -B submission/check.py
```

Compare [output](check_output.txt). For typesetting with Pandoc and TeX Live:

```sh
pandoc submission/proof.md -o proof.pdf -H style.tex -V geometry:margin=20mm -V papersize:a4 -V fontsize=11pt -V fontfamily:newtxtext -V colorlinks=true
```

OpenAI Codex (gpt-6.3-astra xhigh) assisted in research, proofs, code and writing. The action record is a selection of timestamped technical tasks, draft excerpts, code and abbreviated outputs; unrelated and private content is excluded. It is not a full transcript. Early estimates are superseded by the proof.

## References

1. A.-X. Liu, X.-H. Yu and C.-F. Qiao, [Locking Two-Way Distillable Entanglement and the Secret Key Rate with One Classical Bit](https://arxiv.org/abs/2612.26590v1), 16 December 2026. Lemma 1, Theorem 1, Eqs. (9)–(23), p. 5 discussion, End Matter A–B. The original unboundedness result and the collective-test method are theirs.
2. X. Zhang and Z. Cui, [Smaller shields for one-bit locking of two distillation rates](https://github.com/DelicateNorman/pc-266/blob/5e6c026ba6a9362482ecdfb566ed3fb4d6032cae/submission/proof.md), [Physics Commons #2360](https://github.com/OpenRSI-Foundation/physics-commons/issues/2360), especially §4 on summing Bell characters.
3. [Physics Commons PC-266](https://openrsi.foundation/openrsi-physics/#commons/p/PC-266), remaining fraction question. Prior scope: [#133](https://github.com/OpenRSI-Foundation/physics-commons/issues/133) on reverse hashing, [#923](https://github.com/OpenRSI-Foundation/physics-commons/issues/923) on projections, and [#2634](https://github.com/OpenRSI-Foundation/physics-commons/issues/2634) on formal verification of [1].
