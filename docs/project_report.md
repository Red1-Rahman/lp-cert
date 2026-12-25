# Optimality Certificates in Linear Programming: From the Simplex Tableau to Exact Checkers and a Lean 4 Proof Check

**A survey and engineering study**

Student:

Redwan Rahman
Masters of Science
Department of Computer Science and Engineering
BRAC University


Course Instructor:

Prof. Muhammad Kaykobad
Department of Computer Science and Engineering
BRAC University


---

## Abstract

A linear programming (LP) solver normally returns an answer and asks to be trusted. This project studies the alternative taught implicitly in the course syllabus: an answer can come with a certificate that a much smaller program, or a person, can check without repeating the search. A feasible primal and dual pair with equal objective values certifies optimality; Farkas multipliers certify infeasibility; an unbounded ray certifies unboundedness; and the u-v test of the transportation problem is the same dual certificate in a different notation. The report combines a structured literature survey with a small engineering artifact. The artifact contains exact-arithmetic checkers (292 trusted lines of Python), an exact two-phase simplex and a MODI transportation solver that emit certificates, and 23 Lean 4 theorems (201 lines, core Lean only) that machine-check each certificate type on fixed instances. In a seeded experiment on 500 random LPs (232 optimal, 136 infeasible, 132 unbounded) and 300 random transportation problems solved from two starting methods, every certificate passed exact verification. In one LP the default presolve of a floating-point reference solver returned the wrong status, which the exact certificate exposed. At 60 variables and 60 constraints, verifying a certificate was about 700 times faster than producing it with the exact solver. Three failure demonstrations show what certificates do not prove: floating-point answers, a model with a missing constraint, and integer optimality. The main contribution is a trust-boundary analysis that states what each verification layer proves and what it leaves unchecked. It is a synthesis and teaching artifact, not a new algorithm. All source files (code, tests, Lean proofs and documents) are available at https://github.com/Red1-Rahman/lp-cert.

**Keywords:** linear programming, optimality certificate, LP duality, Farkas lemma, simplex tableau, transportation problem, certifying algorithms, exact arithmetic, Lean 4, verification of LLM-generated optimization models

---

## Acknowledgement

First of all, all praise to Almighty Allah for allowing me to complete this project.

I am grateful to my course instructor, Prof. Muhammad Kaykobad, for the course that this work grew out of and for guidance on the choice of topic. I thank my family for their patience and support, and BRAC University for the resources that made this work possible.

[Edit or extend as you wish. Mention any other person who helped.]

---

## Table of Contents

- Declaration
- Approval
- Abstract
- Acknowledgement
- List of Figures
- List of Tables
- List of Code Listings
- Nomenclature
- 1 Introduction
  - 1.1 Motivation and Context
  - 1.2 Problem Statement
  - 1.3 Objectives
  - 1.4 Research Questions
  - 1.5 Expected Outcome
  - 1.6 Scope
  - 1.7 Report Organization
- 2 Background
  - 2.1 Introduction and Theoretical Foundations
  - 2.2 Literature Review
  - 2.3 Similar Systems and Applications
  - 2.4 Related Work
  - 2.5 Research Gaps
- 3 Requirements Analysis
  - 3.1 Functional Requirements
  - 3.2 Non-Functional Requirements
  - 3.3 Course and Stakeholder Demands
  - 3.4 Use Cases
- 4 Research Methodology
  - 4.1 Research Approach
  - 4.2 Data Collection
  - 4.3 Dataset
  - 4.4 Research Workflow
  - 4.5 Tools and Technologies
  - 4.6 Evaluation Methodology
- 5 System Design and Architecture
  - 5.1 Design Goals
  - 5.2 Baseline Architecture
  - 5.3 Proposed Architecture
  - 5.4 Security
  - 5.5 Deployment Architecture
  - 5.6 Data Flow
  - 5.7 Error Handling
- 6 Implementation
  - 6.1 Development Process and Timeline
  - 6.2 Development Details
  - 6.3 Key Modules
  - 6.4 API Design and Documentation
  - 6.5 Code Organization
  - 6.6 Lean Formalization
- 7 Experimental Setup and Evaluation
  - 7.1 Hardware and Software Environment
  - 7.2 Test Cases
  - 7.3 Metrics
  - 7.4 Baselines
  - 7.5 Profiling
- 8 Results and Discussion
  - 8.1 Experimental Results
  - 8.2 Analysis
  - 8.3 Limitations and Threats to Validity
- 9 Engineering Standards
  - 9.1 Relevant Standards
  - 9.2 Software Engineering Philosophy Applied
  - 9.3 Legal and Ethical Considerations
- 10 Conclusion
  - 10.1 Summary
  - 10.2 Future Work
- References
- Appendix A: Frequently Asked Questions
- Appendix B: Reproduction Guide
- Appendix C: Sample Outputs
- Appendix D: Source File Inventory

---

## List of Figures

- Figure 2.1: The producer and checker paradigm
- Figure 4.1: Research workflow
- Figure 5.1: Baseline workflows
- Figure 5.2: Proposed layered architecture
- Figure 5.3: Module architecture and dependencies
- Figure 5.4: Class diagram of the main data types
- Figure 5.5: Sequence diagram of a verified solve
- Figure 5.6: Data flow for the LP certificate pipeline
- Figure 5.7: Data flow for the transportation pipeline
- Figure 6.1: Planned schedule (Gantt chart)

## List of Tables

- Table 1.1: Scope of the project
- Table 2.1: Similar systems and what they certify
- Table 3.1: Functional requirements
- Table 3.2: Non-functional requirements
- Table 3.3: Course and stakeholder demands
- Table 3.4: Use cases
- Table 4.1: Parameters of the random generators
- Table 4.2: Tools and versions
- Table 4.3: Evaluation questions and evidence
- Table 5.1: Fields of the LPResult record
- Table 5.2: Error handling
- Table 6.1: Work breakdown structure
- Table 6.2: Milestones and deliverables
- Table 6.3: Key modules and size
- Table 6.4: Public API summary
- Table 6.5: Lean theorems
- Table 7.1: Environment used for all reported measurements
- Table 7.2: Test inventory
- Table 8.1: Results on random LPs
- Table 8.2: Results on random transportation problems
- Table 8.3: Results of the failure demonstrations
- Table 8.4: Lean build and axiom results
- Table 8.5: Solve time versus check time
- Table 8.6: Trust-boundary matrix
- Table 9.1: Relevant standards and how they are applied
- Table 9.2: Mapping to Washington Accord graduate attributes
- Table 9.3: Licenses of dependencies

## List of Code Listings

- Listing 6.1: Calling the solver and the checker
- Listing 6.2: Excerpt of the Lean optimality theorem
- Listing B.1: Reproduction commands

## Nomenclature

| Abbreviation | Meaning |
|---|---|
| API | Application Programming Interface |
| ASCII | American Standard Code for Information Interchange |
| CI | Continuous Integration |
| CLI | Command-Line Interface |
| CS | Complementary Slackness |
| IEEE | Institute of Electrical and Electronics Engineers |
| ILP | Integer Linear Programming |
| LLM | Large Language Model |
| LP | Linear Programming |
| MIP | Mixed-Integer Programming |
| MODI | Modified Distribution method (u-v method) |
| RQ | Research Question |
| SMT | Satisfiability Modulo Theories |
| TCB | Trusted Computing Base |
| VIPR | Verifying Integer Programming Results (certificate format) |
| WBS | Work Breakdown Structure |

---

# 1 Introduction

## 1.1 Motivation and Context

Linear programming is one of the most widely used tools in operations research, logistics, scheduling and resource allocation. The simplex method introduced by Dantzig [1] and its successors let a user solve problems with thousands of variables in seconds. Yet in most workflows the result is simply trusted. The solver prints "optimal" and an objective value, and the user has no cheap way to find out whether that claim is correct.

This trust can be misplaced. Production solvers rely on floating-point arithmetic [2], numerical tolerances and large code bases. Work on verifying integer programming results reports that such solvers can return incorrect answers because of inexact arithmetic and implementation errors [3]. The idea of *certifying algorithms* [4] offers a remedy: the program returns, together with its answer, evidence that a simple independent checker can validate.

LP already has such evidence built into its theory. A primal solution and a dual solution with equal objective values prove optimality. A Farkas vector proves infeasibility. An unbounded ray proves unboundedness. These are exactly the ideas of the CSE717 syllabus: the final simplex tableau, recognizing optimality, formulating the dual, complementary slackness, and the optimality criterion of the transportation problem. Course topics, however, are usually taught one by one. This report treats them as a single idea, the certificate.

The question has become more urgent because optimization models are now often written by AI systems. Recent work proposes verifying LLM-generated optimization models with LLM-based agents [5] or with exact SMT checks [6]. A certificate can show that a solver's answer is right for a given model, but it cannot show that the model itself matches the real problem. Making this boundary explicit is the central theme of this project.

## 1.2 Problem Statement

Three related problems motivate the work.

1. **Unchecked answers.** Solver output is routinely accepted without evidence. Floating-point results cannot serve as proof, because rounding makes equality tests unreliable.
2. **Fragmented teaching.** Tableau optimality, duality, complementary slackness, Farkas' lemma and the transportation u-v test are taught as separate topics. Students rarely see that all are the same producer and checker pattern.
3. **Overreading of certificates.** A valid certificate is easily mistaken for a guarantee that the whole pipeline is correct. This matters most when the model is machine-generated, since formulation errors pass straight through an optimality certificate.

The author found no single short source that connects the three, but this search was not exhaustive (see Section 2.5).

## 1.3 Objectives

| ID | Objective | Evidence in this report |
|---|---|---|
| O1 | Explain, with derivations, what each LP certificate proves | Section 2.1 |
| O2 | Implement exact checkers for optimality, infeasibility, unboundedness and the transportation u-v test | Sections 5, 6 |
| O3 | Implement an exact simplex and a MODI solver that emit certificates, and verify them independently | Sections 6.2, 8.1 |
| O4 | Machine-check each certificate type on a running example in Lean 4, using core Lean only | Sections 6.6, 8.1 |
| O5 | Evaluate on seeded random instances against an independent reference solver | Sections 7, 8 |
| O6 | Demonstrate three failure modes and state the trust boundary of each verification layer | Sections 8.1, 8.2 |
| O7 | Catalogue the related literature, including solver certificates, proof assistants and LLM-model verification | Section 2, with the full table in `docs/literature_review.md` |

## 1.4 Research Questions

- **RQ1.** What exactly does each LP certificate (optimality pair, Farkas vector, unbounded ray, transportation potentials) prove, and under which assumptions?
- **RQ2.** Do the simplex final tableau and the transportation u-v test produce the same kind of certificate, and can both be verified by one checking principle?
- **RQ3.** What can a proof assistant (Lean 4) add at a small cost, and what does it not add?
- **RQ4.** Where do certificates stop being informative: floating-point arithmetic, formulation faithfulness, and integer optimality?

## 1.5 Expected Outcome

- A short survey-style synthesis with a trust-boundary matrix.
- A reproducible, open artifact: Python package, test suite, demonstrations, and Lean files. All source files are available at https://github.com/Red1-Rahman/lp-cert.
- Measured evidence from a seeded experiment.
- A clear statement of limits, so that the results are not overclaimed.

## 1.6 Scope

**Table 1.1: Scope of the project**

| In scope | Out of scope |
|---|---|
| LP in standard and inequality form | Interior-point and nonlinear methods |
| Certificates for optimality, infeasibility, unboundedness | Verified implementation of the simplex algorithm itself |
| Balanced transportation problem, northwest-corner and least-cost starts, MODI | Unbalanced and capacitated network flow variants |
| Exact rational arithmetic checkers in Python | Floating-point tolerance-based checkers |
| Lean 4 proofs on fixed instances, core Lean only | General formalization of LP duality in Lean (cited, not redone) [7] |
| Small dense instances, seeded random experiments | Industrial-scale or sparse problems |
| Discussion of MIP certificates and LLM-model verification from the literature | Running or training LLMs, reproducing the cited LLM systems |

## 1.7 Report Organization

Chapter 2 gives the mathematical background, the literature review, similar systems, related work and research gaps. Chapter 3 states the requirements and use cases. Chapter 4 describes the research methodology. Chapter 5 presents the design and architecture. Chapter 6 describes the implementation, including the schedule, API and Lean formalization. Chapter 7 describes the experimental setup, and Chapter 8 reports and discusses the results. Chapter 9 covers engineering standards and ethics. Chapter 10 concludes and suggests future work. Appendices contain a FAQ, reproduction steps, sample outputs and a file inventory.

**Availability of source files.** The complete source files of this project (Python package, tests, demonstrations, Lean 4 proofs, the literature review and this report) are available at https://github.com/Red1-Rahman/lp-cert. Every result in Chapter 8 can be reproduced from that repository with the commands in Appendix B.

---

# 2 Background

## 2.1 Introduction and Theoretical Foundations

### 2.1.1 LP forms

Standard form (used by the simplex tableau):

$$\text{(P)}\quad \min\ c^\top x \quad \text{s.t.}\ Ax=b,\ x\ge 0 \qquad\qquad \text{(D)}\quad \max\ b^\top y \quad \text{s.t.}\ A^\top y\le c$$

Inequality form (used in most textbook problems):

$$\max\ c^\top x\ \ \text{s.t.}\ Gx\le h,\ x\ge 0 \qquad\qquad \min\ h^\top w\ \ \text{s.t.}\ G^\top w\ge c,\ w\ge 0$$

Adding slack variables turns the inequality form into standard form. The slack columns form an identity matrix, which is where the dual solution can later be read.

### 2.1.2 Weak duality and the optimality certificate

**Weak duality.** If $x$ is feasible for (P) and $y$ is feasible for (D), then
$c^\top x \ge (A^\top y)^\top x = y^\top Ax = b^\top y.$
The first step uses $x\ge 0$ and $c-A^\top y\ge 0$.

**Certificate of optimality.** If $x$ and $y$ are both feasible and $c^\top x = b^\top y$, then no feasible $x'$ can have $c^\top x' < c^\top x$, since $c^\top x' \ge b^\top y = c^\top x$. Both $x$ and $y$ are optimal. The checker needs only matrix-vector products and comparisons. **Strong duality** states that such a pair exists whenever either problem has an optimal solution, so a certificate always exists.

**Complementary slackness (CS).** At an optimal pair, $x_j\,(c_j-a_j^\top y)=0$ for every $j$. It follows from equal objectives and feasibility, and is checked as a consistency test.

### 2.1.3 Farkas' lemma and unboundedness

**Farkas' lemma** [8]: exactly one of the following holds.
(I) there is $x\ge0$ with $Ax=b$;
(II) there is $y$ with $A^\top y\ge 0$ and $b^\top y<0$.

The easy half is a short proof by contradiction. If both held, then $0\le (A^\top y)^\top x = y^\top Ax = y^\top b < 0$. The harder half (one of them must hold) is stated but not re-proved here. A vector $y$ of type (II) is therefore a **certificate of infeasibility**. Geometrically, $b$ lies outside the cone generated by the columns of $A$, and $y$ defines a separating line.

**Unboundedness certificate.** For (P), a pair $(x_0,d)$ with $x_0$ feasible, $d\ge 0$, $Ad=0$ and $c^\top d<0$. Then $x_0+td$ is feasible for every $t\ge 0$ and its objective tends to $-\infty$.

### 2.1.4 The simplex tableau as a certificate producer

For a basis $B$, the dual candidate is $y^\top=c_B^\top B^{-1}$ and the reduced cost of column $j$ is $\bar c_j=c_j-y^\top a_j$. The tableau is optimal when all $\bar c_j\ge 0$. That condition is the same as $A^\top y\le c$, that is, dual feasibility. Since $y^\top b = c_B^\top B^{-1} b = c^\top x$, the objectives are equal. So an optimal tableau already contains a complete certificate: the final tableau is a producer, and the dual $y$ appears under the columns that started as the identity (the slack columns). If Phase I of the two-phase method ends with a positive artificial sum, the same tableau yields a Farkas vector. If a pivot column has no positive entry, it yields an unbounded ray.

### 2.1.5 Transportation problem and the u-v test

Given costs $c_{ij}$, supplies $s_i$ and demands $d_j$ with $\sum s_i=\sum d_j$:

$$\min \sum_{ij} c_{ij}x_{ij}\quad \text{s.t.}\ \sum_j x_{ij}=s_i,\ \sum_i x_{ij}=d_j,\ x\ge0.$$

The dual is $\max \sum s_iu_i+\sum d_jv_j$ subject to $u_i+v_j\le c_{ij}$. The **u-v (MODI) test** is: a feasible flow is optimal if there are potentials $u,v$ with $c_{ij}-u_i-v_j\ge 0$ in every cell and $=0$ in every cell with positive flow. Then

$$\sum c_{ij}x_{ij}=\sum (u_i+v_j)x_{ij}=\sum s_iu_i+\sum d_jv_j,$$

which is weak duality again. Initial solutions come from the northwest-corner or least-cost rule [9]. MODI improves them by finding a cell with negative reduced cost, building the unique cycle in the basis tree, and shifting flow around it.

### 2.1.6 Certificates and checkers

**Figure 2.1: The producer and checker paradigm**

```text
 problem instance ──► [ PRODUCER: solver, untrusted ] ──► answer + certificate
        │                                                          │
        └──────────────────────────┬───────────────────────────────┘
                                   ▼
                       [ CHECKER: small, trusted ]
                                   │
                         VALID  /  INVALID + reasons
```

A checking procedure is **sound** if it accepts only correct answers, and **complete** if every correct answer has some certificate it accepts. For LP, soundness follows from weak duality and Farkas' easy half, and completeness from strong duality and Farkas' lemma. This is the certifying-algorithm pattern of McConnell et al. [4]. A *trusted computing base* (TCB) is the code one must believe for a verdict to be believable. The design goal is to make it much smaller than the producer.

The simplex algorithm uses Bland's anti-cycling rule [10] in this project, which guarantees termination at the price of speed.

## 2.2 Literature Review

The literature review is a separate document, `docs/literature_review.md`, with a full summary table (abstract, methodology, results, datasets, stated gaps, DOI, venue, IEEE citation) for every source. Searches were run on 24 December 2026 with the four strings of Section 4.2. The review includes 25 sources in four groups: 7 on exact and certified solvers (P001 to P007), 7 on proof assistants (P008 to P014), 7 on verification of LLM-generated optimization models (P015 to P021) and 4 related surveys (P022 to P025). Nine of the 25 sources are dated 2026 and several of those are unrefereed preprints, so the review's own verification notes list the bibliographic details that could not be confirmed. This section summarizes the main findings; no numerical results from the preprints are repeated here.

**Group 1: certificates in exact and certified solvers.** Cheung, Gleixner and Steffy [3] define the VIPR certificate format, built from elementary linear combinations, integer rounding and assumption discharging, and extend an exact rational version of SCIP to emit it, so that an independent checker can verify a result in exact arithmetic (P001). Szeider [11] constructs VIPR certificates from a floating-point ILP solver used as an untrusted oracle, rationalizing its dual multipliers by continued fractions and checking each candidate exactly (P002). Eifler's thesis [12] collects exact rational MILP techniques (safe rounding, precision boosting, completion of VIPR certificates), and Eifler and Gleixner [13] extend VIPR to record and verify Gomory mixed-integer cuts (P003, P006). The SCIP 10.0 release report [14] documents an exact rational solving mode (P004). Casablanca et al. [15] target continuous LP directly, producing primal-dual certificates with a validated gap (P005, preprint). Hoen et al. [16] use VeriPB proof logging to certify MIP presolve reductions on 0-1 programs, motivated by the fact that VIPR supports only feasibility-based reasoning (P007).

**Group 2: proof assistants.** Parsert [17] formalizes LP and a verified solver over the rationals in Isabelle/HOL, using weak duality (P008, preprint). Allamigeon and Katz [18] formalize convex polyhedra in Coq around a verified simplex method and derive Farkas' lemma and LP duality (P011). Dvořák and Kolmogorov [7] prove Farkas-type lemmas and LP duality in Lean 4 over ordered fields, including extensions to infinite coefficients (P009). Bentkamp, Fernández Mir and Avigad [19] and Fernández Mir et al. [20] build CvxLean, a Lean framework for verified reductions of convex problems (P010, P014). The Lean 4 package `leanprover/lp` [21] offers tactics that treat an external solver as an untrusted oracle (P013, software documentation, not tested by the author). Bury and Delahaye [22] integrate a simplex decision procedure into *analytic tableaux* for automated theorem proving, which is unrelated to the simplex tableau of this course despite the similar title (P012).

**Group 3: verification of LLM-generated optimization models.** The methods differ in what they trust. Opt-Verifier [5] uses LLM agents to check structure and solution validity, so its verdicts are not formal certificates (P015). ORSMT [6] uses exact SMT queries to check agreement between the written mathematics and the solver code (P016). FLARE [23] combines LLM autoformalization with Lean proofs of MILP reformulation equivalence, and states that its guarantees are conditional on a faithful formalization (P017). Li et al. [24] derive falsification tests from LP duality and sensitivity analysis and characterize errors that no test in the battery can detect (P018). ModelEquivBench [25] ingests exported LP files into exact rational arithmetic, searches for Farkas multipliers and weak-duality sandwiches, and refuses duality certificates for integer variables because relaxation bounds do not certify integer optima (P019). DualSchool [26] shows that open LLMs are unreliable even at primal-to-dual conversion on small instances (P020), and EquivaMap [27] checks equivalence of formulations through LLM-proposed variable mappings (P021).

**Group 4: surveys and context.** Xiao et al. [28] and Da Ros et al. [29] survey LLMs for optimization modeling and for combinatorial optimization (P022, P023). McConnell et al. [4] is the standard survey of certifying algorithms, and Alkassar et al. [30] argue that pairing certifying algorithms with formally verified result checkers gives trustworthy computation at low cost (P024, P025). The last point is exactly the motivation for the Lean layer of this project.

## 2.3 Similar Systems and Applications

**Table 2.1: Similar systems and what they certify**

| System | What it certifies | Checker | Main trust assumption |
|---|---|---|---|
| Textbook tableau and MODI | Optimality by hand | The student | Arithmetic done correctly |
| Exact SCIP with VIPR [3] | MIP optimality and infeasibility | Independent VIPR checker | Checker; scope of the certificate (presolve is a known limit [16]) |
| VIPR from black-box solvers [11] | ILP bounds from dual multipliers | VIPR checker | Checker; oracle need not be trusted |
| VeriPB proof logging [16] | 0-1 ILP presolve reductions | VeriPB checker | Checker |
| Isabelle/HOL LP solver [17] | Soundness of the solver itself | Isabelle kernel | Kernel; rational arithmetic only |
| Coq-Polyhedra [18] | Simplex, Farkas, duality as theorems | Coq kernel | Kernel |
| Lean duality library [7] | Farkas and strong duality as theorems | Lean kernel | Kernel |
| Lean `linarith` (Mathlib [31]) | Linear arithmetic goals | Lean kernel | Kernel; statement correct |
| `leanprover/lp` [21] | LP bounds from an external solver | Lean kernel | Kernel; statement correct |
| Opt-Verifier [5] | Model consistency (LLM judgment) | LLM agents | LLM verdicts are fallible |
| ORSMT [6] | Model and code agreement, affine rational models | SMT solver | SMT solver; affine rational scope |
| FLARE [23] | MILP reformulation equivalence | Lean kernel | Faithful formalization of the statement |
| ModelEquivBench [25] | LP model equivalence relations | Independent exact re-verification | Exact rational arithmetic; LP scope |
| **This project** | LP and transportation certificates | 292-line Python checkers; Lean on fixed instances | Python interpreter; Lean kernel; the stated problem |

## 2.4 Related Work

The review's cross-source comparison (Section 4 of `docs/literature_review.md`) shows the following points, which matter for this project.

- **Agreement.** Optimization solvers are too complex to verify as programs, so trust shifts to compact certificates checked in exact arithmetic [4], [30], [3]. Floating point is kept for speed but not trusted for conclusions [11], [15].
- **Exact mode versus black box.** Embedding exact arithmetic inside the solver [12], [14] competes with using an untrusted floating-point oracle plus rationalization [11]. The author of the second approach reports that each solves instances the other cannot, so the approaches are complementary.
- **VIPR versus VeriPB.** The VeriPB work argues that optimality-preserving presolve reductions need rules VIPR does not have [16].
- **Proof assistants.** Some work verifies the solving algorithm itself [17], [18], some verifies duality theory [7], some verifies problem reductions [19], and some checks an external solver's certificate [21].
- **LLM-model verification.** The methods disagree about what may be trusted. LLM judges inherit the generator's blind spots and give no formal guarantee [5], falsification tests have provable blind spots [24], and Lean-based equivalence proofs depend on a faithful translation of the problem into Lean [23]. A single accuracy number hides different failure modes [25].

Some claims above are made by authors about competing work, and several sources are preprints. They are reported as claims of those authors.

## 2.5 Research Gaps

1. **Synthesis gap.** The review's novelty check found general surveys of certifying algorithms [4], [30] and surveys of LLMs for optimization [28], [29], plus a Dagstuhl seminar report and tutorials on proof logging. It found no single peer-reviewed survey that follows LP certificates from the simplex tableau and the transportation u-v test, through exact solver formats and Lean 4, to LLM-model verification. This search used arXiv, Semantic Scholar, Google Scholar, publisher pages and repositories, and it was not exhaustive. A similar survey may exist.
2. **Lean for LP certificates.** The review reports that end-to-end documentation and benchmarks of verified LP certificate checkers in Lean 4 are less mature than the Isabelle/HOL and Coq developments [17], [18], although strong duality foundations exist [7].
3. **Trust boundary of model verification.** Every automated verifier of LLM-generated models has a boundary: tests have undetectable errors [24], LLM critics have no soundness guarantee [5], and formal methods are conditional on faithful translation [23]. The precise logical meaning of a certificate for such a model is rarely stated side by side with the others.
4. **Reproducibility.** Several relevant systems need API keys, specialized solvers or large libraries. A small, dependency-light companion artifact is useful for teaching.

This project addresses these gaps with a short synthesis, an explicit trust-boundary matrix, and a small artifact that runs on a laptop with no paid services.

---

# 3 Requirements Analysis

## 3.1 Functional Requirements

**Table 3.1: Functional requirements**

| ID | Requirement | Priority | Verified by |
|---|---|---|---|
| FR1 | Check an optimality certificate for standard-form LP | Must | `test_checkers`, Lean |
| FR2 | Check an optimality certificate for inequality-form LP | Must | `test_checkers`, `test_running_example` |
| FR3 | Check a Farkas infeasibility certificate | Must | `test_checkers`, Lean |
| FR4 | Check an unboundedness certificate | Must | `test_checkers`, Lean |
| FR5 | Check a transportation u-v certificate | Must | `test_transport`, Lean |
| FR6 | Solve LPs exactly (two-phase simplex) and emit the matching certificate for each of the three outcomes | Must | `test_statuses`, `test_random_lps` |
| FR7 | Build northwest-corner and least-cost starts and improve them with MODI | Must | `test_transport` |
| FR8 | Refuse floating-point input unless explicitly converted | Must | `test_checkers` |
| FR9 | Explain every failed check in readable form | Should | `CheckResult.report()` |
| FR10 | Demonstrate three failure modes | Must | `test_demos` |
| FR11 | Machine-check each certificate type in Lean on a running example | Must | `lake build` |
| FR12 | Run a seeded cross-validation experiment against an independent solver | Must | `test_random_lps`, `test_transport` |
| FR13 | Provide copy-paste commands that reproduce every reported result | Must | Appendix B |

## 3.2 Non-Functional Requirements

**Table 3.2: Non-functional requirements**

| ID | Requirement | Target |
|---|---|---|
| NFR1 | Exactness | All checks in rational arithmetic; no tolerance |
| NFR2 | Small trusted base | Checker code of roughly 300 lines, standard library only |
| NFR3 | Reproducibility | Fixed seeds; pinned Lean toolchain; documented versions |
| NFR4 | Zero cost | No paid tools, no external API, no network at run time |
| NFR5 | Portability | Python 3.12, Lean 4.15.0; Lean files use core Lean only (no Mathlib download) |
| NFR6 | Efficiency | Checking much faster than producing a certificate |
| NFR7 | Testability | Positive and negative tests for every checker |
| NFR8 | Honesty | Limitations stated; preprints labeled as such |
| NFR9 | Maintainability | Small modules, docstrings, no hidden global state |

## 3.3 Course and Stakeholder Demands

No questionnaire or interview was conducted. Requirements come from the course brief and the author's own constraints.

**Table 3.3: Course and stakeholder demands**

| Demand | Source | How it is addressed |
|---|---|---|
| Survey paper relevant to the syllabus | Course instructions | Topic built from syllabus items: tableau, duality, complementary slackness, transportation |
| Original, not copied | Academic integrity rules | Own code and text; sources cited; AI use disclosed |
| Doable by one student with limited time | Author's constraints | Scope reduced to a three-day build with tiered goals |
| No paid tools or API costs | Author's constraints | Python standard library, free packages, free Lean |
| Possible path to wider use | Author's goals | Artifact and write-up usable as a base for a later preprint, without promising publication |
| Lean 4 usage if not scope creep | Author's interest | Core Lean only, fixed instances, stop rule on effort |

## 3.4 Use Cases

**Table 3.4: Use cases**

| ID | Use case | Actor | Main flow | Outcome |
|---|---|---|---|---|
| UC1 | Verify an optimal answer | Student or analyst | Provide LP, primal x, dual y; run checker | VALID or INVALID with failed checks |
| UC2 | Verify an infeasibility claim | Student | Provide system and Farkas y | VALID if $A^\top y\ge0$, $b^\top y<0$ |
| UC3 | Verify unboundedness | Student | Provide feasible $x_0$ and ray $d$ | VALID if conditions hold |
| UC4 | Verify a transportation plan | Student | Provide flow, u, v | VALID if u-v test passes |
| UC5 | Learn why certificates are not enough | Student | Run failure demos | Observe float, model, integer failures |
| UC6 | Re-check the formal proofs | Reviewer | Run `lake build` | Lean accepts all theorems, prints axioms |
| UC7 | Reproduce the experiment | Reviewer | Run `pytest` and the experiment demo | Same counts for the same seed |

---

# 4 Research Methodology

## 4.1 Research Approach

The work uses a **mixed approach** with three strands.

1. **Structured literature survey** (qualitative): a documented search, a screening matrix, and a synthesis by group.
2. **Design science** (artifact building): construct checkers, producers and proofs that realize the ideas, then reflect on what they show.
3. **Computational experiment** (quantitative): seeded random instances, an independent reference solver, and timing measurements.

No human participants are involved.

## 4.2 Data Collection

Literature was collected through arXiv, Semantic Scholar, Google Scholar and publisher pages, using four search strings:

- S1: `("linear programming" OR LP) AND (certificate OR Farkas OR "dual solution") AND (verif* OR certif*)`
- S2: `(VIPR OR "exact rational" OR "certifying algorithm") AND ("integer programming" OR MIP)`
- S3: `(Lean OR Isabelle OR Coq) AND ("linear programming" OR simplex OR duality)`
- S4: `(LLM OR "large language model") AND ("optimization modeling" OR autoformulation) AND (verif* OR equivalence OR certificate)`

Inclusion: the source states or checks an LP or MIP certificate, formalizes LP duality or simplex in a proof assistant, verifies LLM-generated optimization models, or is a closely related survey. Exclusion: no certificate concept, duplicate versions, or no accessible text. Candidates were first recorded in a screening matrix (22 rows at the time of writing: 5 include, 14 maybe, 3 exclude). The literature review was then produced with a deep-research tool from a prompt listing 20 starting points and these search strings. It screened them together with additional candidates and included 25 sources: 7 on exact and certified solvers, 7 on proof assistants, 7 on LLM-model verification and 4 related surveys. Searches were run on 24 December 2026. The review notes that the screening-matrix rows themselves were not supplied to the tool, so its selection reflects the starting points and the search results. Peer-review status was recorded for each source, and unresolved details are listed in the review's verification notes.

## 4.3 Dataset

There is no external dataset. All instances are synthetic and generated with seed 717.

**Table 4.1: Parameters of the random generators**

| Generator | Parameter | Range |
|---|---|---|
| LP (inequality form, max) | Variables n, constraints m | each uniform in 1 to 4 |
| | Matrix G entries | integers −3 to 6 |
| | Right-hand side h | integers −4 to 14 |
| | Objective c | integers −3 to 7 |
| Transportation | Sources m, sinks n | each uniform in 2 to 4 |
| | Supplies | integers 1 to 12 |
| | Demands | random split of the total supply |
| | Costs | integers 1 to 15 |

Because entries may be negative, many random LPs are infeasible or unbounded. That is intended: it exercises all three certificate types. It also means the mix of outcomes is not representative of industrial LPs.

## 4.4 Research Workflow

**Figure 4.1: Research workflow**

```text
 topic selection ─► literature search ─► screening matrix ─► literature review
        │                                                            │
        ▼                                                            ▼
 math derivations ─► design checkers/producers ─► implement (Python, Lean)
                                                       │
                                                       ▼
        trust-boundary analysis ◄─ experiments & profiling ◄─ tests
                    │
                    ▼
            report and presentation
```

## 4.5 Tools and Technologies

**Table 4.2: Tools and versions**

| Tool | Version used | Role |
|---|---|---|
| Python | 3.12.3 | Checkers, solvers, demos |
| `fractions` (standard library) | built in | Exact rational arithmetic |
| NumPy | 2.5.4 | Matrix building for the reference solver only |
| SciPy (`linprog`, HiGHS [32], [33]) | 1.18.1 | Independent reference solver and sanity check |
| pytest | 9.2.0 | Test runner |
| Lean 4 [34] | 4.15.0 (core only) | Machine-checked proofs; `omega` and `decide` tactics |
| Lake | with Lean 4.15.0 | Lean build tool |
| Git, GitHub Actions | optional | Version control; CI file written but not run |

The checkers use only the Python standard library. NumPy and SciPy are used only for cross-checking and are not part of the trusted base.

## 4.6 Evaluation Methodology

**Table 4.3: Evaluation questions and evidence**

| Question | Evidence | Section |
|---|---|---|
| Are the checkers sound on known good and bad cases? | Positive and negative unit tests | 8.1 |
| Do producers emit valid certificates in all three outcomes? | 500 random LPs, exact verification | 8.1 |
| Do results agree with an independent solver? | Comparison with HiGHS (status and value) | 8.1 |
| Does the transportation pipeline work from both starts? | 300 problems, 2 starts each, u-v check, comparison with HiGHS | 8.1 |
| Do the Lean proofs check, and on which axioms? | `lake build`, `#print axioms`, negative test | 8.1 |
| What are the limits of certificates? | Three failure demos | 8.1, 8.2 |
| What is the cost of checking relative to solving? | Timing on dense LPs up to 60 by 60 | 7.5, 8.1 |

The decisive rule is that **correctness is established by the exact certificate**, not by agreement with HiGHS. HiGHS is a sanity check; when the two disagree, the exact certificate decides, and the disagreement is investigated and reported.

---

# 5 System Design and Architecture

## 5.1 Design Goals

- **G1. Small trusted base.** Verdicts depend only on short checker code.
- **G2. Separation of producer and checker.** The solver is never trusted; its output is re-verified.
- **G3. Exactness.** Only rational arithmetic is used in checks. Floats are refused.
- **G4. Explainability.** Every failure names the violated condition and the offending index.
- **G5. Reproducibility.** Seeds, versions and commands are documented.
- **G6. Honest scope.** What a verdict proves is stated explicitly.

## 5.2 Baseline Architecture

**Figure 5.1: Baseline workflows**

```text
 (a) Textbook by hand            (b) Typical float solver pipeline
 LP ─► tableau pivots ─►         LP ─► [ floating-point solver ] ─► "optimal, 36.0"
       final tableau ─►                          │
       read answer                               └─ no evidence returned; user must trust
       (checked, if at all,
        by re-doing arithmetic)
```

In (a) checking costs as much as solving. In (b) there is no checking. Both leave the user without portable evidence.

## 5.3 Proposed Architecture

### 5.3.1 Software architecture

**Figure 5.2: Proposed layered architecture**

```text
 ┌────────────────────────────────────────────────────────────────────┐
 │ UNTRUSTED PRODUCERS                                                │
 │  certs.tableau (exact simplex)   certs.transport (NW/LC + MODI)    │
 │  HiGHS via SciPy (float, reference only)   LLM-written models      │
 └───────────────┬────────────────────────────────────────────────────┘
                 │ answer + certificate (x, y) / y / (x0, d) / (flow, u, v)
 ┌───────────────▼────────────────────────────────────────────────────┐
 │ TRUSTED CHECKERS (292 lines, standard library only)                │
 │  core · optimality · farkas · unbounded · check_transport_optimal  │
 └───────────────┬────────────────────────────────────────────────────┘
                 │ CheckResult: VALID / INVALID + reasons
 ┌───────────────▼────────────────────────────────────────────────────┐
 │ INDEPENDENT FORMAL LAYER (optional)                                │
 │  Lean 4 theorems on fixed instances, checked by the Lean kernel    │
 └────────────────────────────────────────────────────────────────────┘
```

**Figure 5.3: Module architecture and dependencies**

```mermaid
flowchart TD

instance(("LP or transportation<br/>instance"))

subgraph producers["Untrusted producers"]
  simplex["Exact two-phase simplex<br/>tableau.py"]
  modi["Northwest corner, least cost, MODI<br/>transport.py"]
end

subgraph checkers["Trusted checkers (292 lines)"]
  opt["Optimality checker<br/>optimality.py"]
  farkas["Farkas checker<br/>farkas.py"]
  unb["Unboundedness checker<br/>unbounded.py"]
  uv["Transportation u-v checker<br/>transport.py"]
  core["Exact arithmetic core<br/>core.py"]
end

subgraph formal["Independent formal layer"]
  lean["Lean 4 proofs on fixed instances<br/>lean/Certs"]
end

exp["Seeded experiments<br/>randomlp.py"]
ref{{"SciPy and HiGHS<br/>float reference solver"}}

instance -->|"solve"| simplex
instance -->|"solve"| modi
simplex -->|"optimal pair"| opt
simplex -->|"Farkas vector"| farkas
simplex -->|"unbounded ray"| unb
modi -->|"flow, u, v"| uv
opt -->|"exact arithmetic"| core
farkas -->|"exact arithmetic"| core
unb -->|"exact arithmetic"| core
uv -->|"exact arithmetic"| core
exp -->|"generates, runs"| producers
exp -->|"verifies"| checkers
exp -.->|"compares status and value"| ref
lean -.->|"same instances, independent proof"| checkers

classDef input fill:#F0E442,stroke:#000000,stroke-width:1.5px,color:#000000
classDef producer fill:#56B4E9,stroke:#000000,stroke-width:1.5px,color:#000000
classDef checker fill:#E69F00,stroke:#000000,stroke-width:1.5px,color:#000000
classDef shared fill:#009E73,stroke:#000000,stroke-width:1.5px,color:#000000
classDef formal fill:#0072B2,stroke:#000000,stroke-width:1.5px,color:#FFFFFF
classDef harness fill:#D55E00,stroke:#000000,stroke-width:1.5px,color:#000000
classDef reference fill:#CC79A7,stroke:#000000,stroke-width:1.5px,color:#000000

class instance input
class simplex,modi producer
class opt,farkas,unb,uv checker
class core shared
class lean formal
class exp harness
class ref reference

style producers fill:none,stroke:#000000,stroke-width:1px,stroke-dasharray:5 4
style checkers fill:none,stroke:#000000,stroke-width:1px,stroke-dasharray:5 4
style formal fill:none,stroke:#000000,stroke-width:1px,stroke-dasharray:5 4
linkStyle default stroke:#000000,stroke-width:1.2px
```

*Colors follow the Okabe-Ito palette: yellow is the input, sky blue the untrusted producers, orange the trusted checkers, bluish green the shared exact-arithmetic core, blue the Lean proofs, vermillion the experiment harness and reddish purple the floating-point reference solver. Dashed arrows are checks outside the call chain. The producers also import `core.py` for exact numbers but are outside the trusted base, and `transport.py` contains both a producer and a checker.

### 5.3.2 Overall system architecture

The system is a library plus demonstrations. There is no server and no network communication. Producers and checkers are Python modules in one package (`certs`), demos are runnable modules (`demos`), tests use pytest, and the Lean project is a separate directory that shares no code with Python but encodes the same instances.

### 5.3.3 Backend architecture

The backend is the `certs` Python package. All numbers are `fractions.Fraction`. Input conversion happens in `core.to_frac`, which accepts `int`, `str` and `Fraction`, and raises `TypeError` for `float`. Each checker returns a `CheckResult` listing named checks, each with a pass flag and a short explanation.

### 5.3.4 Frontend architecture

There is no graphical frontend. Interaction is through the Python API and command-line demonstrations, which print readable reports. This is a deliberate choice: the artifact is meant to be inspected, not operated.

### 5.3.5 UI design (command-line output)

A typical checker report (taken from a real run):

```text
Optimality certificate (max c.x, Gx<=h, x>=0): VALID
  [PASS] primal: x >= 0
  [PASS] primal: G x <= h
  [PASS] dual: w >= 0
  [PASS] dual: G^T w >= c
  [PASS] equal objectives: c.x = h.w  (c.x=36, h.w=36)
  [PASS] complementary slackness
```

A failing check names the condition and the first violated index, for example `[FAIL] primal: A x = b  (row 0: 18014398509481983/18014398509481984 != 1)`.

### 5.3.6 Database design

No database is used. Persistent data are source files only. The in-memory structures are listed below.

**Table 5.1: Fields of the LPResult record**

| Field | Meaning |
|---|---|
| `status` | `optimal`, `infeasible` or `unbounded` |
| `objective`, `x` | Optimal value and point (original variables) |
| `dual` | Optimal dual: y for standard form, w for inequality form |
| `farkas` | Infeasibility certificate |
| `ray`, `x0` | Unbounded direction and a feasible start point |
| `iterations`, `basis`, `tableau`, `col_names`, `cost`, `history` | Solver trace for display |
| `std`, `x_std`, `y_std`, `ray_std`, `x0_std` | Standard-form data for independent checking |

`TransportSolution` holds `flow`, `u`, `v`, `cost`, `basis` and a per-pivot log. `CheckResult` holds a title and a list of `(name, ok, detail)`.

### 5.3.7 UML diagrams

**Figure 5.4: Class diagram of the main data types**

```mermaid
classDiagram
    class CheckResult {
        +title
        +checks
        +valid
        +add(name, ok, detail)
        +failed()
        +report()
    }
    class LPResult {
        +status
        +objective
        +x
        +dual
        +farkas
        +ray
        +x0
        +iterations
    }
    class TransportSolution {
        +flow
        +u
        +v
        +cost
        +basis
        +iterations
    }
    class tableau {
        <<module>>
        +solve_standard_form()
        +solve_max_le()
        +format_tableau()
    }
    class transport {
        <<module>>
        +northwest_corner()
        +least_cost()
        +solve_transportation()
        +check_transport_optimal()
    }
    class checkers {
        <<module>>
        +check_optimality()
        +check_max_le_optimality()
        +check_farkas()
        +check_unbounded()
    }
    tableau ..> LPResult : returns
    transport ..> TransportSolution : returns
    transport ..> CheckResult : returns
    checkers ..> CheckResult : returns
```

**Figure 5.5: Sequence diagram of a verified solve**

```mermaid
sequenceDiagram
    participant U as User or demo
    participant S as Solver (untrusted)
    participant C as Checker (trusted)
    participant L as Lean (optional)
    U->>S: LP instance (c, G, h)
    S-->>U: status and certificate
    U->>C: instance and certificate
    C-->>U: CheckResult (VALID or INVALID with reasons)
    U->>L: lake build (fixed instance)
    L-->>U: theorems accepted or error
```

## 5.4 Security

The relevant threats are about integrity of verification rather than confidentiality.

- **Untrusted producer.** The solver, HiGHS or an LLM may be wrong or adversarial. Mitigation: every answer is re-verified by the checker, which never uses the solver's internal state.
- **Silent numerical error.** Mitigation: floats are refused; the failure demo shows why.
- **Checker bugs.** The checker is the trusted base. Mitigation: it is short (292 lines), has positive and negative unit tests, and is cross-checked by an independent reference solver and by Lean on fixed instances. It is not itself formally verified.
- **Specification gap.** A proof or check is only as meaningful as the problem statement given to it. This is the main limit of the project (Section 8.2).
- **Supply chain.** The checkers use only the Python standard library; Lean files use only core Lean. NumPy and SciPy are confined to reference experiments.
- **Input validation.** Dimensions are checked first; mismatches produce a failed `dimensions` check rather than an exception.

## 5.5 Deployment Architecture

The artifact runs locally: `pip install -r requirements.txt` for the Python side and `lake build` for Lean (Lean 4.15.0 is selected by the `lean-toolchain` file). A GitHub Actions workflow that runs both is included but has not been executed by the author, so it should be checked on its first run.

## 5.6 Data Flow

**Figure 5.6: Data flow for the LP certificate pipeline**

```text
 (c, G, h) ─► solve_max_le ─► LPResult
                               │ optimal    : x, w
                               │ infeasible : Farkas w
                               │ unbounded  : x0, ray d
                               ▼
   check_max_le_optimality / check_farkas_le / check_unbounded_max_le
                               ▼
                           CheckResult
```

**Figure 5.7: Data flow for the transportation pipeline**

```text
 (cost, supply, demand) ─► northwest_corner | least_cost ─► (flow, basis tree)
          ─► MODI loop: potentials u,v ─► reduced costs ─► entering cell
             ─► tree path (cycle) ─► shift theta ─► new basis ─► repeat until all >= 0
          ─► TransportSolution (flow, u, v)
          ─► check_transport_optimal ─► CheckResult
```

## 5.7 Error Handling

**Table 5.2: Error handling**

| Condition | Handling |
|---|---|
| Float passed to a checker | `TypeError` with an explanation (unless explicitly converted by the caller) |
| Dimension mismatch | Failed check named `dimensions`; no crash |
| Unbalanced transportation problem | `ValueError`: add a dummy source or sink first |
| Basis is not a spanning tree | `RuntimeError` |
| MODI exceeds 1000 iterations | `RuntimeError` (possible cycling) |
| Degenerate tie in simplex | Bland's rule (smallest index) guarantees termination |
| Redundant equality row | Artificial variable stays at zero; dual still valid for the original system |

---

# 6 Implementation

## 6.1 Development Process and Timeline

The process was an incremental, test-first loop: derive the formula, write the checker, write a positive and a negative test, then write the producer and cross-validate. The original plan was two weeks (about 40 hours). Because of other commitments it was reduced to a three-day build (about 20 to 24 hours), with the work divided into tiers so that lower-priority items could be dropped.

### 6.1.1 Work breakdown structure

**Table 6.1: Work breakdown structure**

| WP | Work package | Main outputs | Planned hours |
|---|---|---|---|
| WP1 | Literature search and screening | Screening matrix, literature review | 4 |
| WP2 | Mathematical derivations and running example | Section 2.1, hand-solved examples | 2 |
| WP3 | Python checkers and tests | `core`, `optimality`, `farkas`, `unbounded`, `transport` (checker) | 4 |
| WP4 | Producers: exact simplex and MODI | `tableau`, `transport` (solver) | 5 |
| WP5 | Lean 4 proofs | Four theorem files and axiom check | 4 |
| WP6 | Experiments, demos, profiling | `randomlp`, `demos` | 3 |
| WP7 | Report and presentation | This report, slide deck | 4 |

### 6.1.2 Timeline

**Figure 6.1: Planned schedule (Gantt chart; update with actual dates)**

```text
 Work package                     | Day 1 | Day 2 | Day 3 |
 ---------------------------------+-------+-------+-------+
 WP1 Literature (parallel, light) | ██    | █     | █     |
 WP2 Math and running example     | ██    |       |       |
 WP3 Checkers and tests           | ███   | █     |       |
 WP4 Producers (simplex, MODI)    | ██    | ███   |       |
 WP5 Lean proofs                  | █     | ███   |       |
 WP6 Experiments and profiling    |       | ██    | █     |
 WP7 Report and slides            |       |       | ████  |
```

### 6.1.3 Milestones and deliverables

**Table 6.2: Milestones and deliverables**

| Milestone | Deliverable | Done when |
|---|---|---|
| M1 | Running example solved by hand | Numbers recorded: optimum 36, transportation cost 640 |
| M2 | Checkers with tests | Positive and negative unit tests pass |
| M3 | Producers emit certificates | All three LP outcomes verified exactly |
| M4 | Lean proofs | `lake build` succeeds, no `sorry` |
| M5 | Experiments and report | Results table filled, report and slides submitted |

Actual dates: [FILL].

## 6.2 Development Details

- **Exact arithmetic.** All numbers are `fractions.Fraction`. This removes rounding entirely, at a cost in speed (Section 7.5).
- **Two-phase simplex.** Rows are multiplied by −1 where needed to make the right-hand side nonnegative, and the sign vector is remembered to map duals back. Phase I minimizes the sum of artificial variables.
- **Infeasibility certificate.** If Phase I ends above zero, the Phase I dual $\pi=c_B^\top B^{-1}$ satisfies $A^\top\pi\le 0$ and $b^\top\pi>0$. The Farkas vector is $y=-\pi$ (with signs restored).
- **Unboundedness certificate.** If an entering column has no positive entry, the ray has $d_j=1$ and $d_{B_k}=-T_{kj}$ for basic variables.
- **Dual extraction.** On optimality, $y=c_B^\top B^{-1}$ is read from the columns of the initial identity. For inequality-form problems the dual of the maximization is $w=-y$ and equals the reduced costs under the slack columns.
- **Redundant rows.** If an artificial variable cannot be pivoted out after Phase I, its row is redundant; it stays at zero and the dual remains valid for the original system.
- **Bland's rule.** The smallest-index entering variable and smallest-index tie-break in the ratio test guarantee finite termination [10].
- **Transportation.** The northwest-corner rule handles degenerate ties by allocating a zero to keep $m+n-1$ basic cells. The least-cost start completes its basis to a spanning tree using a union-find structure. MODI computes potentials by traversing the tree, selects the most negative reduced cost, finds the unique tree path between the entering row and column, alternates signs along the cycle, and removes the leaving cell with the smallest flow.

## 6.3 Key Modules

**Table 6.3: Key modules and size**

| Module | Role | Lines | Trusted |
|---|---|---|---|
| `certs/core.py` | Exact conversion, vector helpers, `CheckResult` | 111 | Yes |
| `certs/optimality.py` | Optimality checkers | 72 | Yes |
| `certs/farkas.py` | Farkas checkers | 41 | Yes |
| `certs/unbounded.py` | Unboundedness checkers | 40 | Yes |
| `certs/transport.py` | Transportation checker (28 lines) and solver | 227 | Checker only |
| `certs/tableau.py` | Exact two-phase simplex | 195 | No |
| `certs/randomlp.py` | Random generators and experiments | 119 | No |
| `demos/` (5 files) | Demonstrations and experiment runner | 187 | No |
| `tests/` (6 files) | 34 tests | 243 | n/a |
| `lean/Certs/` (5 files) | Lean 4 proofs | 201 | Kernel |

The trusted checker total is 111 + 72 + 41 + 40 + 28 = 292 lines.

## 6.4 API Design and Documentation

**Table 6.4: Public API summary**

| Function | Inputs | Returns |
|---|---|---|
| `check_optimality(A, b, c, x, y)` | Standard form data, primal and dual | `CheckResult` |
| `check_max_le_optimality(c, G, h, x, w)` | Inequality form data | `CheckResult` |
| `check_farkas(A, b, y)` / `check_farkas_le(G, h, w)` | System and multipliers | `CheckResult` |
| `check_unbounded(A, b, c, x0, d)` / `check_unbounded_max_le(c, G, h, x0, d)` | Start point and ray | `CheckResult` |
| `check_transport_optimal(cost, supply, demand, flow, u, v)` | Transportation data and potentials | `CheckResult` |
| `solve_standard_form(A, b, c, trace=False)` | Standard form | `LPResult` |
| `solve_max_le(c, G, h, trace=False)` | Inequality form | `LPResult` |
| `solve_transportation(cost, supply, demand, initial)` | `initial` is `northwest` or `least_cost` | `TransportSolution` |
| `format_tableau(T, basis, cost, names, cols)` | Solver trace | Text |

All checkers accept `int`, `str` such as `"3/2"` and `Fraction`; `float` raises `TypeError`.

**Listing 6.1: Calling the solver and the checker**

```python
from certs import solve_max_le, check_max_le_optimality

c, G, h = [3, 5], [[1, 0], [0, 2], [3, 2]], [4, 12, 18]
r = solve_max_le(c, G, h)                    # untrusted producer
print(r.status, r.objective, r.x, r.dual)    # optimal 36 [2, 6] [0, 3/2, 1]
print(check_max_le_optimality(c, G, h, r.x, r.dual).report())   # trusted check
```

## 6.5 Code Organization

```text
lp-cert/                     (repository: https://github.com/Red1-Rahman/lp-cert)
├── README.md
├── docs/            deep_research_prompt.md, literature_review.md, project_report.md
├── python/
│   ├── certs/       core, optimality, farkas, unbounded, transport, tableau, randomlp
│   ├── demos/       running_example, failure_float, failure_missing_constraint,
│   │                failure_integer_gap, random_experiment
│   └── tests/       test_checkers, test_running_example, test_statuses,
│                    test_random_lps, test_transport, test_demos
├── lean/            lakefile.lean, lean-toolchain, Certs/{Optimality,Farkas,Unbounded,
│                    Transport,Axioms}.lean
└── .github/workflows/ci.yml   (written, not executed)
```

## 6.6 Lean Formalization

Lean files use only core Lean 4.15.0. The key idea is to write rational points $(X/D,\,Y/D)$ with an integer denominator $D>0$ and clear denominators in every inequality. Each theorem is then a statement about integers that the `omega` decision procedure proves, and it holds for **all rational feasible points**, not only integers.

**Listing 6.2: Excerpt of the Lean optimality theorem**

```lean
def Feasible (X Y D : Int) : Prop :=
  0 < D ∧ 0 ≤ X ∧ 0 ≤ Y ∧ X ≤ 4 * D ∧ 2 * Y ≤ 12 * D ∧ 3 * X + 2 * Y ≤ 18 * D

theorem upper_bound (X Y D : Int) (h : Feasible X Y D) : 3 * X + 5 * Y ≤ 36 * D := by
  unfold Feasible at h; omega
```

**Table 6.5: Lean theorems**

| File | Theorems | What is proved |
|---|---|---|
| `Optimality.lean` | 9 | (2, 6) feasible; every feasible rational point has objective at most 36; dual identity with multipliers (0, 3, 2) scaled by 2; dual feasibility; dual value; complementary slackness |
| `Farkas.lean` | 4 | $y=(1,-1)$ satisfies the Farkas conditions; the system $x_1+x_2=1$, $x_1+x_2=2$ has no solution; cone separation example |
| `Unbounded.lean` | 3 | Ray conditions; points $(1+t,t)$ stay feasible; for every bound M there is a feasible point with objective below M |
| `Transport.lean` | 7 | Optimal flow feasible with cost 640; reduced costs nonnegative and zero on used cells; dual value 640; every feasible rational flow costs at least 640 |
| `Axioms.lean` | 0 | Prints the axioms used by selected theorems |

Total: 23 theorems in 201 lines. These are proofs about **fixed instances**. They do not formalize LP duality in general; for that, the report cites Dvořák and Kolmogorov [7].

---

# 7 Experimental Setup and Evaluation

## 7.1 Hardware and Software Environment

**Table 7.1: Environment used for all reported measurements**

| Item | Value |
|---|---|
| Operating system | Linux 6.18 (container, x86-64) |
| CPU | Intel Xeon @ 2.10 GHz, 1 core available |
| Memory | about 4 GB |
| Python | 3.12.3 |
| NumPy, SciPy, pytest | 2.5.4, 1.18.1, 9.2.0 |
| Lean | 4.15.0 (core only, no Mathlib) |
| Random seed | 717 |

> Note for the author: these numbers were produced in an AI-assisted sandbox. Re-run the commands in Appendix B on your own computer, and update this table and the numbers in Chapter 8 if they differ. Counts from seeded random instances should match if your Python and SciPy produce the same reference verdicts; timings will differ.

## 7.2 Test Cases

**Table 7.2: Test inventory**

| Test file | Tests | Covers |
|---|---|---|
| `test_checkers.py` | 12 | Good and bad optimality certificates, float refusal, exactified float failure, Farkas, unboundedness, dimension errors |
| `test_running_example.py` | 4 | Values 36, (2, 6), (0, 3/2, 1); dual equals reduced costs under slack columns; tableau rendering |
| `test_statuses.py` | 6 | Infeasible, negative right-hand sides, unbounded, redundant row, inequality-form outcomes, degenerate vertex |
| `test_transport.py` | 7 | Known optimum 640, hand certificate, bad flows rejected, initial solutions are spanning trees, unbalanced refused, 300 random problems |
| `test_random_lps.py` | 1 | 500 random LPs: certificates valid, agreement with HiGHS, all three outcomes occur |
| `test_demos.py` | 4 | Running example and three failure demos |
| **Total** | **34** | |

## 7.3 Metrics

- **Certificate validity rate:** proportion of emitted certificates accepted by the exact checker (target 100%).
- **Agreement with reference:** status and objective value (relative tolerance $10^{-7}$ against the float solver).
- **Outcome coverage:** counts of optimal, infeasible, unbounded cases.
- **MODI pivots:** total pivots per initial method.
- **Time:** median wall-clock seconds for solving (exact), checking (exact) and the reference solver; number of simplex pivots; maximum digits in tableau numerators and denominators.
- **Formal checks:** Lean build success, count of theorems, axioms used, rejection of a deliberately false statement.

## 7.4 Baselines

- **Reference solver:** HiGHS [32] through SciPy [33]. It is a float solver and is used only for cross-checking.
- **Hand calculation:** the running example solved by hand before coding (optimum 36 at (2, 6); transportation cost 640).
- **Brute force:** for the integer-gap demonstration, enumeration over a small integer box.
- **Negative controls:** deliberately wrong certificates, a false Lean statement, and a float converted to an exact rational.

## 7.5 Profiling

For $n$ variables and $n$ constraints, random dense LPs with positive data (always optimal) were solved and checked, three repetitions per size, taking medians.

---

# 8 Results and Discussion

## 8.1 Experimental Results

### 8.1.1 Unit tests

All 34 tests pass (about 2.3 seconds on the environment in Table 7.1).

### 8.1.2 Random LPs

**Table 8.1: Results on random LPs (seed 717, 500 instances)**

| Measure | Result |
|---|---|
| Optimal | 232 |
| Infeasible | 136 |
| Unbounded | 132 |
| Certificates failing exact verification | 0 |
| Unexplained disagreements with HiGHS | 0 |
| HiGHS default presolve wrong, exact certificate valid | 1 (instance 117) |
| Reference verdict inconclusive (skipped) | 0 |

In instance 117, the exact solver returned *unbounded* with feasible point $(0,3,5/3,0)$ and ray $(0,1,1/3,1)$; the exact checker accepted both, and a plain-Python check confirmed that $x_0+1000d$ satisfies every constraint with objective 12348. HiGHS with default settings returned *infeasible*. With presolve disabled, or with the problem written in explicit standard form, HiGHS returned *unbounded*, in agreement with the exact certificate. This was observed with SciPy 1.18.1 in the environment of Table 7.1 and may not reproduce on other versions.

### 8.1.3 Random transportation problems

**Table 8.2: Results on random transportation problems (300 instances, two starts each)**

| Measure | Northwest corner | Least cost |
|---|---|---|
| Invalid u-v certificates | 0 | 0 |
| Cost disagreements with HiGHS | 0 | 0 |
| Total MODI pivots | 503 | 195 |

The running example (costs 8, 6, 10 / 9, 12, 13; supply 30, 40; demand 20, 25, 25) reaches cost 640 from both starts: the northwest-corner start has cost 725 and needs two pivots (650, then 640); the least-cost start has cost 650 and needs one pivot. The final flow is [[0, 25, 5], [20, 0, 20]] with potentials u = (0, 3), v = (6, 6, 10).

### 8.1.4 Failure demonstrations

**Table 8.3: Results of the failure demonstrations**

| Demo | What happens | What it shows |
|---|---|---|
| Floating-point pair | For min x s.t. 3x = 1, the double nearest 1/3 gives 3x = 18014398509481983/18014398509481984, which is not 1; the exact check fails at `A x = b` and at complementary slackness; raw floats are refused | Rounding is fatal for proofs |
| Missing constraint | The model without $3x+2y\le18$ is solved to a valid certificate with objective 42 at (4, 6); that point has $3x+2y=24>18$ and violates the real problem, whose optimum is 36 | A certificate does not prove faithfulness |
| Integer gap | For max x + y s.t. 2x + 2y ≤ 3, the LP relaxation has a valid certificate with value 3/2, but the best integer value is 1 | An LP dual does not certify integer optimality |

### 8.1.5 Lean results

**Table 8.4: Lean build and axiom results**

| Item | Result |
|---|---|
| Clean `lake build` | Succeeds in about 10.6 seconds |
| `sorry` | None |
| Axioms of `upper_bound`, `no_solution`, `farkas_combination`, `unbounded`, `lower_bound` | `propext`, `Quot.sound` |
| Axioms of `complementary_slackness` | None |
| Axioms of the packaged `optimal` theorems (two) | `propext`, `Classical.choice`, `Quot.sound` |
| Negative test: claim $3X+5Y\le 35D$ | Rejected by `omega` with a counterexample |

### 8.1.6 Solve time versus check time

**Table 8.5: Solve time versus check time (median of 3 runs, dense positive LPs, n variables and n constraints)**

| n | Exact simplex (s) | Exact check (s) | HiGHS (s) | Pivots | Max digits | Solve / check |
|---|---|---|---|---|---|---|
| 5 | 0.0018 | 0.00015 | 0.0015 | 10 | 4 | about 12 |
| 10 | 0.0110 | 0.00037 | 0.0015 | 19 | 5 | about 30 |
| 20 | 0.1353 | 0.00126 | 0.0022 | 62 | 7 | about 107 |
| 30 | 0.9749 | 0.00280 | 0.0026 | 191 | 8 | about 348 |
| 40 | 1.6689 | 0.00470 | 0.0029 | 196 | 7 | about 355 |
| 60 | 7.6027 | 0.01060 | 0.0039 | 357 | 9 | about 717 |

The full seeded experiment (500 LPs plus 300 transportation problems with two starts) runs in about 2.3 seconds.

## 8.2 Analysis

**Checking is cheap and the producer is untrusted.** The exact solver grows steeply with size (7.6 s at n = 60), while checking grows gently (0.011 s). HiGHS is far faster than the exact simplex, which is expected for a compiled solver, but it cannot supply evidence. The practical pattern is to run a fast float solver and verify its answer with a cheap exact check, or to run the exact producer when evidence is needed.

**Answer to RQ1.** An optimality pair proves optimality for the stated model, by weak duality. A Farkas vector proves infeasibility of the stated system. An unbounded ray proves unboundedness. Transportation potentials prove optimality of the stated flow. Each proof rests on one inequality chain and is checked by matrix-vector products.

**Answer to RQ2.** Yes. In the running example the dual read from the reduced costs under the slack columns, $(0,3/2,1)$, passes the same checker as any solver-produced dual. The u-v potentials pass `check_transport_optimal`, and the dual value equals the primal cost (640). The u-v test is LP dual feasibility with slackness, written in transportation notation.

**Answer to RQ3.** Lean adds machine-checked proofs that the stated bounds hold for all rational feasible points, at small cost: 23 theorems, 201 lines, 10.6 seconds to build, no external library. It does not verify the Python code, the simplex algorithm or the modeling step, and the theorems are about fixed instances. A reader must trust that the Lean statement faithfully expresses the intended problem. This is the same specification gap that FLARE [23] states for its Lean-based reformulation proofs, and it is why the Lean layer here is small, auditable and tied to fixed instances. The case for checking with a small, formally verified checker rather than verifying the solver follows Alkassar et al. [30].

**Answer to RQ4.** Certificates stop at the edge of the model they are given (Table 8.3). They also stop at the arithmetic they use, and they do not transfer from the LP relaxation to integer optimality. These are the structural limits, not defects of any one tool. The integer limit agrees with ModelEquivBench [25], which refuses duality certificates for integer variables for the same reason.

**Trust-boundary matrix.** The central synthesis of this report is the following table.

**Table 8.6: Trust-boundary matrix**

| Layer | Certificate and producer | Checker | What a pass proves | What a pass does not prove | Trusted base |
|---|---|---|---|---|---|
| L0. Textbook | Final tableau or u-v potentials, by hand | The student | Optimality of the stated model, if arithmetic is right | Arithmetic slips; formulation faithfulness | The student |
| L1. Exact checker (this project) | Any producer, including float solvers | Python, `Fraction`, 292 lines | Exact feasibility and equal objectives for the stated model | Faithfulness; integer optimality from an LP dual; checker bugs | Python, checker code |
| L2. Proof assistant (this project) | Fixed instance | Lean kernel | The stated bound holds for all rational feasible points | That the Lean statement matches the real problem; Python code correctness | Lean kernel, standard axioms, the written statement |
| L3. Certified MIP solvers [3], [11], [16] | Branch-and-bound proof in VIPR format; VeriPB logs for presolve | Independent VIPR or VeriPB checker | MIP optimality or infeasibility claim for the stated model | Presolve reductions need extra proof logging [16]; faithfulness | Checker; certificate scope |
| L4. LLM-generated model pipelines [5], [6], [23], [25] | LLM formulation | LLM agents [5], SMT [6], Lean [23] or exact rational certificates [25] | Depends on the verifier: exact checks within a stated scope for [6], [23], [25]; fallible judgments for [5] | Anything beyond the checker's scope; faithfulness of the translation into the checker's language; LLM verdicts are not proofs | The verifier itself |

The matrix shows the key idea: each layer reduces the trusted base for one question while leaving another question open. The "missing constraint" demonstration sits between L1 and L4. It passes every L1 and L2 check and is wrong only at the faithfulness step that L4 tries to address.

**The HiGHS observation.** One instance in 500 shows that a mature float solver can return a wrong status in a default configuration. The experiment cannot say how common this is, and the cause was not investigated. What it demonstrates is the value of checking, not a judgement on HiGHS.

## 8.3 Limitations and Threats to Validity

- **Small, synthetic instances.** Dimensions of 1 to 4 (and up to 60 for timing) and random integer data are far from industrial LPs. Degenerate and ill-conditioned structured instances are under-represented.
- **Mix of outcomes.** About 54% of random LPs are infeasible or unbounded because entries can be negative. This is useful for coverage but not representative.
- **Reference solver.** HiGHS agreement is a sanity check, not ground truth. The exact certificates are the ground truth.
- **Environment.** All measurements come from one single-core container. Timings will differ, and the HiGHS anomaly depends on the SciPy version.
- **Trusted checker.** The Python checker is tested but not formally verified. Lean proofs are on fixed instances and are separate from the Python code.
- **Bland's rule.** Slow in practice; MODI has only an iteration cap, so cycling on special degenerate instances is not excluded.
- **Integer and mixed-integer problems.** Only demonstrated through the gap example; no MIP certificates were generated or checked.
- **Literature coverage.** The search was not exhaustive and covers recent preprints that may change. The novelty claim is therefore tentative.
- **No LLM experiments.** The LLM-verification layer is discussed from the literature, not reproduced.

---

# 9 Engineering Standards

## 9.1 Relevant Standards

**Table 9.1: Relevant standards and how they are applied**

| Standard or code | Relevance | Application in this project |
|---|---|---|
| IEEE 754-2019 [2] | Floating-point arithmetic and rounding | Explains why float results cannot be certificates; floats refused in checkers |
| ISO/IEC 25010 [35] | Software product quality model | Correctness, maintainability, testability, portability mapped to NFR1 to NFR9 |
| ISO/IEC/IEEE 29119-1 [36] | Software testing concepts | Positive, negative and random tests; independent oracle |
| ISO/IEC/IEEE 29148 [37] | Requirements engineering | Identified, prioritized, verifiable requirements (Chapter 3) |
| IEEE 1016 [38] | Software design descriptions | Architecture, data and interface descriptions (Chapter 5) |
| ACM Code of Ethics [39] | Professional conduct | Section 9.3 |
| Sustainable Development Goals | SDG 4 (quality education); SDG 9 (industry, innovation and infrastructure) | A teaching artifact; trustworthy optimization tooling |

**Table 9.2: Mapping to Washington Accord graduate attributes (course project level)**

| Attribute | Evidence |
|---|---|
| Engineering knowledge | Duality, Farkas, simplex, transportation theory |
| Problem analysis | Identification of the trust problem and its three failure modes |
| Design and development of solutions | Layered producer and checker architecture |
| Investigation | Seeded experiments, reference comparison, profiling |
| Modern tool usage | Python, Lean 4, SciPy/HiGHS, pytest |
| Ethics | Section 9.3 |
| Communication | Report and presentation |
| Project management | WBS, schedule, tiers, stop rules |
| Lifelong learning | Self-learning of Lean 4 |
| Individual and team work | Not applicable; solo project |

The mapping describes how the project touches these attributes; it is not a claim of accreditation compliance.

## 9.2 Software Engineering Philosophy Applied

- **Do not trust, verify.** The certifying-algorithm principle [4] organizes the whole architecture.
- **Small trusted computing base.** Spend effort on the 292 lines that matter, not on the producer.
- **Independent oracles.** Tests compare against a different solver and a different method (Lean) so that a shared bug is unlikely.
- **Exactness before speed.** Correctness evidence is never traded for performance.
- **Explainable failure.** A failed check says which condition failed and where.
- **Reproducibility.** Seeds, versions, and one-command reproduction.
- **Simplicity (KISS, YAGNI).** No GUI, no database, no unnecessary dependencies; tiered goals with stop rules.
- **Honesty about scope.** Each claim is paired with its limit.

## 9.3 Legal and Ethical Considerations

### 9.3.1 Copyright, licensing and attribution

All external ideas and results are cited. No text, code or figures from third-party papers are reproduced; descriptions are paraphrased. Dependencies are used under their open-source licenses.

**Table 9.3: Licenses of dependencies**

| Dependency | License |
|---|---|
| NumPy, SciPy | BSD-3-Clause |
| pytest | MIT |
| Lean 4 | Apache-2.0 |

The project's own license is [FILL: for example MIT]. Verify license statements against each project's current repository before publishing the code.

### 9.3.2 Privacy, consent and human subjects

The project uses no personal data and no human participants. Instances are synthetic. No ethics-board approval was needed. If a later extension surveys users, consent and anonymization will be required.

### 9.3.3 Academic integrity and AI assistance

An AI assistant (Claude, by Anthropic) helped draft code, tests, Lean proofs and parts of this report. The author reviewed the work, ran the code and tests, and is responsible for all claims. This is disclosed in the Declaration. Results produced in the assistant's sandbox should be re-run by the author (Section 7.1). Literature claims were drawn from the cited sources and from deep-research reports, and every citation must be opened and verified by the author before submission. Preprints are labeled as unrefereed.

### 9.3.4 Potential harm and responsible use

The main risk is **overreliance**: a valid certificate may be read as a guarantee that a plan is safe or a model is right. Section 8.2 and the failure demos state clearly that it is not. In safety-relevant uses, the formulation, the data and the interpretation need separate review. LP is a general-purpose tool with civilian and potentially military logistics uses. This project is an educational artifact with no application-specific functionality, and the author does not intend or support harmful use.

### 9.3.5 Professional codes

The work follows the ACM Code of Ethics [39]: avoid harm (1.2), be honest and trustworthy (1.3), respect the work required to produce new ideas and honor licenses (1.5), give comprehensive and thorough evaluations of systems including limitations (2.5). The principles of honesty, competence and responsibility to society are common to engineering codes such as those of WFEO and FEANI. The author has not reviewed those documents or the IIIT framework in detail for this report; cite them only if the department requires it.

---

# 10 Conclusion

## 10.1 Summary

This report treated the CSE717 topics of the final simplex tableau, duality, complementary slackness, Farkas-type arguments and the transportation u-v test as one idea: an answer accompanied by a certificate that a small checker can verify. A 292-line exact Python checker, an exact simplex and MODI solver that emit certificates, and 23 Lean theorems on a running example made the idea concrete. In 500 random LPs and 300 random transportation problems every certificate was valid, and in one LP the exact certificate exposed a wrong status from a float solver in default settings. Verification was up to about 700 times faster than exact solving at the largest size tested. Three failure demonstrations and the trust-boundary matrix show where certificates stop: at the model, at the arithmetic, and at integrality. The contribution is a synthesis and a teaching artifact, not a new algorithm.

## 10.2 Future Work

- Complete the literature review table and a fuller novelty check, then consider a short preprint.
- Replace instance-level Lean proofs by general ones, building on Dvořák and Kolmogorov [7], and add the general transportation duality lemma.
- Generate and check certificates for mixed-integer problems in the VIPR format [3], [11].
- Add a certified or interval-arithmetic bridge so that fast float solvers can be used with exact rational reconstruction of certificates.
- Evaluate LLM-generated LP formulations with local open-weight models, using the checkers to separate solver errors from formulation errors.
- Extend the solvers to revised simplex, sparse data, larger instances and unbalanced transportation problems.
- Run and harden the CI workflow.

---

# References


[1] G. B. Dantzig, *Linear Programming and Extensions*. Princeton, NJ, USA: Princeton Univ. Press, 1963.

[2] *IEEE Standard for Floating-Point Arithmetic*, IEEE Std 754-2019, 2019.

[3] K. K. H. Cheung, A. Gleixner, and D. E. Steffy, "Verifying integer programming results," in *Integer Programming and Combinatorial Optimization (IPCO 2017)*, ser. Lecture Notes in Computer Science, vol. 10328. Cham, Switzerland: Springer, 2017, pp. 148–160, doi: 10.1007/978-3-319-59250-3_13.

[4] R. M. McConnell, K. Mehlhorn, S. Näher, and P. Schweitzer, "Certifying algorithms," *Computer Science Review*, vol. 5, no. 2, pp. 119–161, 2011, doi: 10.1016/j.cosrev.2010.09.009.

[5] H. Liu *et al.*, "Opt-Verifier: Unleashing the power of LLMs for optimization modeling via dual-side verification," arXiv:2605.29556, 2026, doi: 10.48550/arXiv.2605.29556, preprint (also listed at ICML 2026; proceedings record not verified).

[6] R. Zhang, C. Zhou, J. Lin, Y. Wu, D. Ge, and W. Song, "ORSMT: Unleashing the potential of satisfiability modulo theories for semantic verification and repair in LLM-based optimization," arXiv:2610.29145, 2026, doi: 10.48550/arXiv.2610.29145, preprint.

[7] M. Dvořák and V. Kolmogorov, "Duality theory in linear optimization and its extensions: formally verified," *Annals of Formalized Mathematics*, vol. 2, 2026, doi: 10.46298/afm.14253.

[8] J. Farkas, "Theorie der einfachen Ungleichungen," *Journal für die reine und angewandte Mathematik*, vol. 124, pp. 1–27, 1902.

[9] F. L. Hitchcock, "The distribution of a product from several sources to numerous localities," *Journal of Mathematics and Physics*, vol. 20, no. 1–4, pp. 224–230, 1941.

[10] R. G. Bland, "New finite pivoting rules for the simplex method," *Mathematics of Operations Research*, vol. 2, no. 2, pp. 103–107, 1977.

[11] S. Szeider, "VIPR certificate construction from black-box ILP solvers," in *Proc. 32nd Int. Conf. Principles and Practice of Constraint Programming (CP 2026)*, ser. LIPIcs, vol. 379. Dagstuhl, Germany: Schloss Dagstuhl, 2026, pp. 52:1–52:14, doi: 10.4230/LIPIcs.CP.2026.52.

[12] L. D. Eifler, "Algorithms and certificates for exact mixed integer programming," Ph.D. dissertation, Technische Universität Berlin, Berlin, Germany, 2025.

[13] L. Eifler and A. Gleixner, "Safe and verified Gomory mixed-integer cuts in a rational mixed-integer program framework," *SIAM Journal on Optimization*, vol. 34, no. 1, pp. 742–763, 2024, doi: 10.1137/23M156046X.

[14] C. Hojny *et al.*, "The SCIP Optimization Suite 10.0," arXiv:2511.18580, 2025, doi: 10.48550/arXiv.2511.18580, preprint.

[15] E. Casablanca, M. Sidaway, S. Soudjani, and P. Zuliani, "Verified linear programming via tolerance-aware precision boosting," arXiv:2609.11721, 2026, doi: 10.48550/arXiv.2609.11721, preprint.

[16] A. Hoen, A. Oertel, A. Gleixner, and J. Nordström, "Certifying MIP-based presolve reductions for 0-1 integer linear programs," in *Integration of Constraint Programming, Artificial Intelligence, and Operations Research (CPAIOR 2024)*, ser. Lecture Notes in Computer Science, vol. 14742. Cham, Switzerland: Springer, 2024, pp. 310–328, doi: 10.1007/978-3-031-60597-0_20.

[17] J. Parsert, "Linear programming in Isabelle/HOL," arXiv:2403.19639, 2024, doi: 10.48550/arXiv.2403.19639, preprint.

[18] X. Allamigeon and R. D. Katz, "A formalization of convex polyhedra based on the simplex method," *Journal of Automated Reasoning*, vol. 63, no. 2, pp. 323–345, 2019, doi: 10.1007/s10817-018-9477-1.

[19] A. Bentkamp, R. Fernández Mir, and J. Avigad, "Verified reductions for optimization," in *Tools and Algorithms for the Construction and Analysis of Systems (TACAS 2023)*, ser. Lecture Notes in Computer Science, vol. 13994. Cham, Switzerland: Springer, 2023, pp. 74–92, doi: 10.1007/978-3-031-30820-8_8.

[20] R. Fernández Mir, P. B. Jackson, S. Bhat, A. Goens, and T. Grosser, "Transforming optimization problems into disciplined convex programming form," in *Intelligent Computer Mathematics (CICM 2024)*, ser. Lecture Notes in Computer Science, vol. 14960. Cham, Switzerland: Springer, 2024, pp. 183–202, doi: 10.1007/978-3-031-66997-2_11.

[21] "leanprover/lp: Linear programming tactics and verified solver for Lean 4," software documentation. [Online]. Available: https://github.com/leanprover/lp

[22] G. Bury and D. Delahaye, "Integrating simplex with tableaux," in *Automated Reasoning with Analytic Tableaux and Related Methods (TABLEAUX 2015)*, ser. Lecture Notes in Computer Science, vol. 9323. Cham, Switzerland: Springer, 2015, pp. 86–101, doi: 10.1007/978-3-319-24312-2_7.

[23] H. Robbins, C. Lawless, M. Udell, and E. Vitercik, "FLARE: Verifying MILP reformulations with LLM-based theorem proving," arXiv:2608.25220, 2026, doi: 10.48550/arXiv.2608.25220, preprint.

[24] H. Li *et al.*, "Falsification-based verification of LLM-generated optimization models: Sound test batteries and their detection limits," arXiv:2607.16646, 2026, doi: 10.48550/arXiv.2607.16646, preprint.

[25] P. Zhu and J. Xu, "ModelEquivBench: Certifying multi-relational evaluation of LLM-generated optimization models," arXiv:2607.29431, 2026, doi: 10.48550/arXiv.2607.29431, preprint.

[26] M. Klamkin, A. Deza, S. Cheng, H. Zhao, and P. Van Hentenryck, "DualSchool: How reliable are LLMs for optimization education?," arXiv:2505.21775, 2025, doi: 10.48550/arXiv.2505.21775, preprint.

[27] H. Zhai, C. Lawless, E. Vitercik, and L. Leqi, "EquivaMap: Leveraging LLMs for automatic equivalence checking of optimization formulations," arXiv:2502.14760, 2025, doi: 10.48550/arXiv.2502.14760, preprint.

[28] Z. Xiao *et al.*, "A survey of optimization modeling meets LLMs: Progress and future directions," in *Proc. 34th Int. Joint Conf. on Artificial Intelligence (IJCAI 2025)*, 2025, pp. 10742–10750, doi: 10.24963/ijcai.2025/1192.

[29] F. Da Ros, M. Soprano, L. Di Gaspero, and K. Roitero, "Large language models for combinatorial optimization: A systematic review," *ACM Computing Surveys*, vol. 58, no. 11, pp. 1–53, 2026, doi: 10.1145/3801961.

[30] E. Alkassar, S. Böhme, K. Mehlhorn, C. Rizkallah, and P. Schweitzer, "An introduction to certifying algorithms," *it – Information Technology*, vol. 53, no. 6, pp. 287–293, 2011, doi: 10.1524/itit.2011.0655.

[31] The mathlib Community, "The Lean mathematical library," in *Proc. 9th ACM SIGPLAN Int. Conf. on Certified Programs and Proofs (CPP 2020)*. New York, NY, USA: ACM, 2020, doi: 10.1145/3372885.3373824.

[32] Q. Huangfu and J. A. J. Hall, "Parallelizing the dual revised simplex method," *Mathematical Programming Computation*, vol. 10, no. 1, pp. 119–142, 2018.

[33] P. Virtanen *et al.*, "SciPy 1.0: Fundamental algorithms for scientific computing in Python," *Nature Methods*, vol. 17, pp. 261–272, 2020.

[34] L. de Moura and S. Ullrich, "The Lean 4 theorem prover and programming language," in *Automated Deduction (CADE-28)*, ser. Lecture Notes in Computer Science, vol. 12699. Cham, Switzerland: Springer, 2021.

[35] *Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model*, ISO/IEC 25010.

[36] *Software and systems engineering — Software testing — Part 1: General concepts*, ISO/IEC/IEEE 29119-1:2022.

[37] *Systems and software engineering — Life cycle processes — Requirements engineering*, ISO/IEC/IEEE 29148:2018.

[38] *IEEE Standard for Information Technology — Systems Design — Software Design Descriptions*, IEEE Std 1016-2009.

[39] Association for Computing Machinery, *ACM Code of Ethics and Professional Conduct*, 2018. [Online]. Available: https://www.acm.org/code-of-ethics

> Before submission, open and verify every entry above (authors, venue, year, DOI, pages), especially the 2026 items and the preprints. The sources marked in `docs/literature_review.md` Section 6 (verification notes) have known open points. Entries [1], [3], and the standards were written from the author's own knowledge, not from the review, and also need checking.


# Appendix A: Frequently Asked Questions

**Q1. Why exact fractions instead of floats with a tolerance?**
A tolerance turns "equal" into "close enough", which is not a proof. Exact rationals make the checks decisions, and the cost is speed (Section 8.1.6).

**Q2. Why can a valid certificate still be wrong?**
It proves optimality for the model that was checked. If the model omits a constraint or misstates the objective, the certificate is valid for the wrong problem (Table 8.3, missing-constraint demo).

**Q3. Does an LP dual prove an integer program optimal?**
No. It bounds the LP relaxation. The integer-gap demo has LP value 3/2 and integer value 1. Integer optimality needs branch-and-bound proofs [3], [11].

**Q4. Are the Lean proofs general proofs of LP duality?**
No. Each proves statements for a fixed instance, for all rational feasible points. General duality is formalized elsewhere [7].

**Q5. Why does Lean list `Classical.choice` for some theorems?**
`propext`, `Quot.sound` and `Classical.choice` are the standard axioms of Lean's classical setting. The bound theorems use only the first two; the packaged `optimal` theorems also pull in `Classical.choice`, probably through tactic machinery. The build output is the authority, and the cause was not investigated.

**Q6. Why not use Mathlib?**
To keep the build offline, fast and dependency-free. `omega` suffices for linear arithmetic over integers.

**Q7. Why Bland's rule?**
It guarantees termination on degenerate problems. Faster rules exist but add complexity.

**Q8. What does the HiGHS result mean?**
In one instance, the default configuration returned a wrong status, while the exact certificate was valid. It illustrates the point of certificates. It is not a general claim about HiGHS, and it may be specific to the tested version.

**Q9. Is this publishable?**
Not as it stands. It is a course-level synthesis with a small artifact. Possible next steps are a completed literature review, a stronger novelty check and a preprint, with no guarantee of acceptance anywhere.

---

# Appendix B: Reproduction Guide

**Listing B.1: Reproduction commands**

```bash
git clone https://github.com/Red1-Rahman/lp-cert.git
cd lp-cert/python
pip install -r requirements.txt
python -m pytest -q                         # 34 tests
python -m demos.running_example             # tableau, dual, transportation, certificates
python -m demos.failure_float
python -m demos.failure_missing_constraint
python -m demos.failure_integer_gap
python -m demos.random_experiment           # 500 LPs and 300 transportation problems

cd ../lean
lake build                                  # needs Lean 4.15.0 (elan reads lean-toolchain)
```

The repository is at https://github.com/Red1-Rahman/lp-cert. Expected: 34 tests pass; the experiment prints 232 optimal, 136 infeasible, 132 unbounded for seed 717, zero invalid certificates, and the transportation counts in Table 8.2; `lake build` prints the axioms for the selected theorems.

---

# Appendix C: Sample Outputs

**Final simplex tableau of the running example (first five columns; reduced costs for the minimization form of −c)**

```text
 basis |   x1   x2   s1   s2   s3 |  rhs
-----------------------------------------
    x1 |    1    0    0 -1/3  1/3 |    2
    s1 |    0    0    1  1/3 -1/3 |    2
    x2 |    0    1    0  1/2    0 |    6
-----------------------------------------
    rc |    0    0    0  3/2    1 |  -36
```

The reduced costs under the slack columns, (0, 3/2, 1), are the optimal dual; the objective of the minimization form is −36, so the maximum is 36.

**Transportation result from the northwest-corner start**

```text
pivot 1: enter (1, 0) (reduced cost -5), leave (1, 1), theta=15, cost -> 650
pivot 2: enter (0, 2) (reduced cost -2), leave (0, 0), theta=5, cost -> 640
     0    25     5 |   30  u=0
    20     0    20 |   40  u=3
    20    25    25   (demand)
   v=6   v=6  v=10
```

---

# Appendix D: Source File Inventory

All files listed below are in the repository at https://github.com/Red1-Rahman/lp-cert.

| File | Purpose |
|---|---|
| `python/certs/core.py` | Exact conversion, helpers, `CheckResult` |
| `python/certs/optimality.py` | Optimality checkers |
| `python/certs/farkas.py` | Infeasibility checkers |
| `python/certs/unbounded.py` | Unboundedness checkers |
| `python/certs/transport.py` | Transportation checker, initial solutions, MODI |
| `python/certs/tableau.py` | Exact two-phase simplex with certificates |
| `python/certs/randomlp.py` | Seeded generators and experiments |
| `python/demos/*.py` | Running example, failure demos, experiment runner |
| `python/tests/*.py` | 34 tests |
| `lean/Certs/*.lean` | Lean 4 proofs and axiom printout |
| `docs/deep_research_prompt.md` | Prompt for the literature review |
| `docs/literature_review.md` | Literature review table (to be generated) |
| `.github/workflows/ci.yml` | CI workflow (not executed) |