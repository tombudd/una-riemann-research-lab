# UNA Riemann Hypothesis Research Lab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tombudd/una-riemann-research-lab/blob/main/una_riemann_research_lab.ipynb)

> **Authorship Provenance:** `EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA`  
> **Epistemic Status:** `FINITE_CRITICAL_LINE_ZEROS_AND_LI_POSITIVITY_CONSISTENT_WITH_RH_BUT_UNIVERSAL_RIEMANN_HYPOTHESIS_REMAINS_OPEN`

A self-contained, zero-dependency Python 3 standard-library and Lean 4 formal-verification research laboratory for the **Riemann Hypothesis** (Clay Millennium Prize Problem #4).

---

## Epistemic Boundary (Important)

- **This repository does NOT prove the Riemann Hypothesis.**
- Finite critical-line zero verifications, Keiper–Li positivity ($\lambda_1 \dots \lambda_{20} > 0$), and finite Robin/Lagarias checks are classified strictly as `SELF_CONTAINED_NUMERICAL_CRITICAL_LINE_VERIFICATION_NOT_A_PROOF`.
- Machine-checked Lean 4 theorems are classified strictly as `COMPUTED_EXACT` for their stated finite arithmetic identities.

---

## Key Verified Results (Pure Python Stdlib + Lean 4)

| Module / Verification | Result | Runtime |
|---|---|---:|
| **Keiper–Li Cauchy Integral ($\lambda_1 \dots \lambda_{20}$)** | Zero-independent evaluation of $\ln(2\xi(1/(1-w)))$ on $|w|=0.65$; $\lambda_1$ matches exact analytic constant to **`9.02e-17`** (full IEEE-754 float64 precision); all 20 strictly positive & monotonically increasing | `0.005s` |
| **Critical-Line Zeros & Turing Completeness ($T \le 500$)** | All **269 nontrivial zeros** in $[0, 500]$ found on $\mathrm{Re}(s) = 1/2$ (`14.134725142` … `498.580781311`); Riemann–von Mangoldt $M(500) = 269.586731 \implies S(500) = -0.586731$ (zero missed zeros) | `0.058s` |
| **Robin (1984) & Lagarias (2002) Elementary Equivalents** | Exact integer $\sigma(n)$ sieve up to $N = 20{,}000$: confirms $n = 5040$ exception ($\sigma(5040) = 19344 > 19237.06$), zero Robin violations for $5041 \le n \le 20000$ (tightest at $n = 10080$, ratio `0.985819`), zero Lagarias violations | `0.015s` |
| **Exact Rational Bernoulli & Negative-Odd Zeta** | Exact `fractions.Fraction` $B_0 \dots B_{12}$ and $\zeta(-1) = -1/12$, $\zeta(-3) = 1/120$, $\zeta(-5) = -1/252$ | `< 0.001s` |
| **Lean 4 Formal Sublemmas (`riemann_sublemmas.lean`)** | **15/15 zero-axiom theorems** (`#print axioms`: none) using structurally recursive $O(\sqrt{n})$ kernel-computed `isqrt`, `sigma`, and `primePi` (`sigma 5040 = 19344`, `primePi 200 = 46`) | `< 1s` |

---

## Reproduction

```bash
# Run all Python test suites (9/9 tests, pure Python 3 stdlib, < 0.15s)
python3 test_riemann_research_lab.py
python3 test_riemann_keiper_li_and_turing.py

# Kernel-verify all 15 zero-axiom Lean 4 theorems (requires Lean 4)
lean riemann_sublemmas.lean
```

See [RIEMANN_RESEARCH_REPORT.md](./RIEMANN_RESEARCH_REPORT.md) for the complete $\lambda_1 \dots \lambda_{20}$ table, Lean 4 theorem inventory, and audit notes.
