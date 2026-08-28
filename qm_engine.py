import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import customtkinter as ctk
import math
import re
import csv
import struct

# Import Hybrid C++/Rust Engine Bridge
import gateflow_engine_bridge

# Optional PIL support for exporting canvas as PNG
try:
    from PIL import Image, ImageTk, ImageGrab
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False


def solve_quine_mccluskey_academic(num_vars, minterms, var_names):
    """Academic Quine-McCluskey & Petrick's Prime Implicant Reduction Engine"""
    if not minterms:
        return "Y = 0", [], ["Step 1: No minterms present (Σm = Ø)", "Step 2: Output Y is constantly 0", "Step 3 (Final Minimal Expression): Y = 0"]

    if len(minterms) == (2 ** num_vars):
        return "Y = 1", [], [f"Step 1: All {2**num_vars} cells are 1 (Σm = All)", "Step 2: Complete grid coverage (A + ¬A = 1)", "Step 3 (Final Minimal Expression): Y = 1"]

    def m_to_bin(m):
        return f"{m:0{num_vars}b}"

    def count_ones(b_str):
        return b_str.count('1')

    groups = {}
    for m in minterms:
        b = m_to_bin(m)
        ones = count_ones(b)
        groups.setdefault(ones, []).append((b, [m]))

    all_prime_implicants = []
    
    while groups:
        next_groups = {}
        used = set()
        sorted_keys = sorted(groups.keys())

        for i in range(len(sorted_keys) - 1):
            k1 = sorted_keys[i]
            k2 = sorted_keys[i + 1]
            if k2 != k1 + 1:
                continue

            for t1, m1 in groups[k1]:
                for t2, m2 in groups[k2]:
                    diffs = [idx for idx in range(num_vars) if t1[idx] != t2[idx]]
                    if len(diffs) == 1:
                        d_idx = diffs[0]
                        merged_term = t1[:d_idx] + '-' + t1[d_idx+1:]
                        merged_minterms = sorted(list(set(m1 + m2)))
                        
                        used.add(t1)
                        used.add(t2)
                        
                        ones = merged_term.count('1')
                        if merged_term not in [t for t, m in next_groups.get(ones, [])]:
                            next_groups.setdefault(ones, []).append((merged_term, merged_minterms))

        for k in groups:
            for term, m_list in groups[k]:
                if term not in used:
                    if (term, m_list) not in all_prime_implicants:
                        all_prime_implicants.append((term, m_list))

        groups = next_groups

    # Selection of essential prime implicants (Greedy Set Cover)
    uncovered = set(minterms)
    selected_implicants = []

    for m in minterms:
        covering = [pi for pi in all_prime_implicants if m in pi[1]]
        if len(covering) == 1 and covering[0] not in selected_implicants:
            selected_implicants.append(covering[0])
            uncovered.difference_update(covering[0][1])

    while uncovered:
        best_pi = max(all_prime_implicants, key=lambda pi: len(set(pi[1]) & uncovered))
        selected_implicants.append(best_pi)
        uncovered.difference_update(best_pi[1])

    def term_to_expr(term):
        res = ""
        for i, char in enumerate(term):
            if char == '1':
                res += var_names[i]
            elif char == '0':
                res += f"¬{var_names[i]}"
        return res if res else "1"

    group_colors = ["#00F0FF", "#B066FF", "#FFD700", "#FF4D8D", "#00FF9D", "#FF9F43", "#54A0FF"]
    group_details = []
    final_terms = []
    calc_steps = []

    sop_str_list = []
    for m in minterms:
        t_raw = ""
        for j in range(num_vars):
            bit = (m >> (num_vars - 1 - j)) & 1
            t_raw += var_names[j] if bit else f"¬{var_names[j]}"
        sop_str_list.append(t_raw)

    calc_steps.append(f"Step 1 (Canonical SOP Minterms): Y = Σm({', '.join(map(str, minterms))}) = {' + '.join(sop_str_list)}")

    for idx, (term, m_list) in enumerate(selected_implicants):
        expr = term_to_expr(term)
        final_terms.append(expr)
        clr = group_colors[idx % len(group_colors)]
        
        eliminated_vars = [var_names[i] for i, char in enumerate(term) if char == '-']
        elim_str = f"Variables ({', '.join(eliminated_vars)}) eliminated" if eliminated_vars else "No variables eliminated"

        group_type = "Octet (8 cells)" if len(m_list)==8 else ("Quad (4 cells)" if len(m_list)==4 else ("Pair (2 cells)" if len(m_list)==2 else "Singleton"))

        group_details.append({
            "term": expr,
            "minterms": m_list,
            "pattern": term,
            "color": clr,
            "type": group_type
        })

        calc_steps.append(f"Step 2 (Group {idx+1} [{group_type}] - Color {clr}): Minterms m{m_list} (Pattern '{term}') ➔ {elim_str} ➔ Term: '{expr}'")

    final_expression = f"Y = {' + '.join(final_terms)}"
    calc_steps.append(f"Step 3 (Final Minimal Expression): {final_expression}")

    return final_expression, group_details, calc_steps
