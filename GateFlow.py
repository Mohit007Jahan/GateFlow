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


class GateFlowApp:
    """
    GateFlow 2.0 Ultimate: Digital Logic & Computer Architecture Suite
    Complete Academic-Grade Suite featuring:
    1. Single Gate Simulator & CMOS Transistor Metrics
    2. Combinational Circuits & 4-Bit ALU with CPU Status Flags
    3. Custom Boolean Expression & K-Map Solver
    4. Zero-Overlap 7400 IC Chip Breadboard Visualizer
    5. Automated Binary Test Vector Oscilloscope & Custom Delay Calculator
    6. Interactive Student Quiz Challenge
    7. 10-Category Bilingual Super Cheat Sheet
    8. 8-Bit SAP-1 / Von Neumann CPU Architecture Simulator (Fetch-Decode-Execute Bus & Animated Packets)
    9. Sequential Logic, Shift Registers (SISO/SIPO/PIPO) & Interactive FSM State Transition Graph
    10. IEEE 754 32-Bit Floating-Point Visual Bitfield & Multi-Base Converter Suite
    """
    
    THEMES = {
        "Cyberpunk Dark": {
            "mode": "dark",
            "bg_dark": "#0B0717",
            "bg_card": "#150E28",
            "bg_canvas": "#0F0B1E",
            "canvas_grid": "#241A42",
            "accent_primary": "#00FF9D",
            "accent_hover": "#33FFA3",
            "accent_secondary": "#B066FF",
            "accent_tertiary": "#00F0FF",
            "gate_fill": "#1E143B",
            "success": "#00FF9D",
            "warning": "#FFB033",
            "error": "#FF4D8D",
            "text": "#F3F4F6",
            "text_secondary": "#D8B4FE",
            "text_muted": "#9482C7",
            "wire_active": "#00FF9D",
            "wire_active_glow": "#00472B",
            "wire_inactive": "#38295E",
            "wire_highlight": "#33FFA3",
            "card_border": "#281B4E"
        },
        "Academic Light": {
            "mode": "light",
            "bg_dark": "#F3F4F6",
            "bg_card": "#FFFFFF",
            "bg_canvas": "#F8FAFC",
            "canvas_grid": "#CBD5E1",
            "accent_primary": "#2563EB",
            "accent_hover": "#1D4ED8",
            "accent_secondary": "#7C3AED",
            "accent_tertiary": "#0891B2",
            "gate_fill": "#EFF6FF",
            "success": "#16A34A",
            "warning": "#EA580C",
            "error": "#DC2626",
            "text": "#111827",
            "text_secondary": "#4B5563",
            "text_muted": "#9CA3AF",
            "wire_active": "#2563EB",
            "wire_active_glow": "#BFDBFE",
            "wire_inactive": "#CBD5E1",
            "wire_highlight": "#60A5FA",
            "card_border": "#E5E7EB"
        },
        "Breadboard Green": {
            "mode": "dark",
            "bg_dark": "#0A1A12",
            "bg_card": "#122B1E",
            "bg_canvas": "#0B1D14",
            "canvas_grid": "#1A3D2A",
            "accent_primary": "#FFD700",
            "accent_hover": "#FFE44D",
            "accent_secondary": "#10B981",
            "accent_tertiary": "#F97316",
            "gate_fill": "#183B29",
            "success": "#10B981",
            "warning": "#FFD700",
            "error": "#EF4444",
            "text": "#ECFDF5",
            "text_secondary": "#6EE7B7",
            "text_muted": "#34D399",
            "wire_active": "#FFD700",
            "wire_active_glow": "#4D4100",
            "wire_inactive": "#1F4D35",
            "wire_highlight": "#FFE44D",
            "card_border": "#1E4731"
        },
        "Matrix Code": {
            "mode": "dark",
            "bg_dark": "#050505",
            "bg_card": "#0F0F0F",
            "bg_canvas": "#080808",
            "canvas_grid": "#1A2E1C",
            "accent_primary": "#00FF41",
            "accent_hover": "#66FF8C",
            "accent_secondary": "#008F11",
            "accent_tertiary": "#00FF88",
            "gate_fill": "#0A240F",
            "success": "#00FF41",
            "warning": "#00FFCC",
            "error": "#FF0033",
            "text": "#00FF41",
            "text_secondary": "#00B32D",
            "text_muted": "#00661A",
            "wire_active": "#00FF41",
            "wire_active_glow": "#004D14",
            "wire_inactive": "#003B0F",
            "wire_highlight": "#66FF8C",
            "card_border": "#005517"
        }
    }

    GATE_TYPES = ["AND", "OR", "NOT", "NAND", "NOR", "XOR", "XNOR"]

    GATE_EXPLANATIONS = {
        "EN": {
            "AND": {"title": "🔒 The Bank Vault Door (AND Gate)", "analogy": "Imagine a bank vault with key locks. ALL keys (A, B, C...) must be turned ON for the door to open (1)! If even one key is 0, the vault stays locked (0).", "rule": "Output is 1 ONLY if ALL inputs are 1."},
            "OR": {"title": "💡 The Room Light Switches (OR Gate)", "analogy": "Imagine a bedroom with multiple light switches. Turning ON Switch A OR Switch B OR Switch C lights up the bulb (1). The room is dark (0) only if ALL are OFF!", "rule": "Output is 1 if AT LEAST ONE input is 1."},
            "NOT": {"title": "🙃 The Opposite Machine (NOT Gate)", "analogy": "Think of a silly robot sibling who always does the opposite of what you say! Say YES (1), it outputs NO (0). Say NO (0), it outputs YES (1). It flips signals upside down!", "rule": "Inverts the signal (0 becomes 1, 1 becomes 0)."},
            "NAND": {"title": "🚨 The Burglar Alarm (NAND Gate)", "analogy": "The opposite of an AND gate! It stays ON (1) peacefully all the time, UNLESS all security sensors detect a burglar (1 AND 1), which trips the system OFF to 0!", "rule": "Output is 0 ONLY if ALL inputs are 1 (Anti-AND)."},
            "NOR": {"title": "🤫 The Quiet Library Gate (NOR Gate)", "analogy": "A library quiet sign stays ON (1) only when EVERYONE is quiet (0 AND 0). If any student makes noise (1), the quiet light turns OFF (0)!", "rule": "Output is 1 ONLY if ALL inputs are 0 (Anti-OR)."},
            "XOR": {"title": "🍦 The Parity / Choice Gate (XOR Gate)", "analogy": "Odd Parity Detector! Gives 1 when an ODD number of inputs are 1 (e.g. 1,0 or 1,0,0). Gives 0 when an EVEN number of inputs match.", "rule": "Output is 1 if an ODD number of inputs are 1 (Odd parity)."},
            "XNOR": {"title": "👯 The Twin Match Detector (XNOR Gate)", "analogy": "Even Parity Detector! Gives 1 when an EVEN number of inputs are 1 (e.g. 0,0 or 1,1 or 1,1,0,0).", "rule": "Output is 1 if an EVEN number of inputs are 1 (Even parity)."}
        },
        "BN": {
            "AND": {"title": "🔒 ব্যাংক ভল্ট দরজা (অ্যান্ড গেট)", "analogy": "মনে করুন একটি ব্যাংক ভল্টে ২টি বা তার বেশি লক আছে। সবগুলো চাবি অন (১) করলে তবেই ভল্ট খুলবে (১)। যেকোনো ১টি চাবি না থাকলে (০) ভল্ট বন্ধই থাকবে (০)।", "rule": "সবগুলো ইনপুট ১ হলেই কেবল আউটপুট ১ হবে।"},
            "OR": {"title": "💡 ঘরের লাইট সুইচ (অর গেট)", "analogy": "একটি ঘরে একাধিক সুইচ আছে। যেকোনো ১টি সুইচ অন করলেই (A, B বা C) লাইট জ্বলে উঠবে (১)। সব সুইচ অফ থাকলেই ঘর অন্ধকার (০)।", "rule": "কমপক্ষে ১টি ইনপুট ১ হলেই আউটপুট ১ হবে।"},
            "NOT": {"title": "🙃 উল্টো কথা বলা রোবট (নট গেট)", "analogy": "একটি দুষ্টু ছোট ভাই বা রোবটের কথা ভাবুন যে সব সময় আপনার উল্টো কাজ করে! আপনি হ্যা (১) বললে সে না (০) বলবে, আর আপনি না (০) বললে সে হ্যা (১) বলবে!", "rule": "সংকেত উল্টে দেয় (০ কে ১ এবং ১ কে ০ বানায়)।"},
            "NAND": {"title": "🚨 অ্যালার্ম সিকিউরিটি সিস্টেম (ন্যান্ড গেট)", "analogy": "অ্যান্ড গেটের ঠিক উল্টো! এটি সব সময় শান্তভাবে ১ (অন) থাকে, কেবল সব সেন্সরই যখন চোর শনাক্ত করে (১), তখন অ্যালার্ম বাজিয়ে ০ হয়ে যায়!", "rule": "সব ইনপুট ১ হলেই কেবল আউটপুট ০ হবে।"},
            "NOR": {"title": "🤫 নিরব লাইব্রেরির নিয়ম (নর গেট)", "analogy": "লাইব্রেরির পিনপতন নিরবতার সাইন অন (১) থাকে কেবল সবাই চুপ থাকলে (০)। যেকোনো ছাত্র কথা বললে (১) নিরবতার সাইন বন্ধ হয়ে যায় (০)।", "rule": "সব ইনপুট ০ হলেই কেবল আউটপুট ১ হবে।"},
            "XOR": {"title": "🍦 বিজোড় প্যারিটি গেট (এক্স-অর গেট)", "analogy": "বিজোড় সংখ্যক ১ থাকলে আউটপুট ১ হয়! (যেমন ১-০, ০-১, বা ১-০-০)। জোড় সংখ্যক ১ থাকলে আউটপুট ০।", "rule": "বিজোড় সংখ্যক ইনপুট ১ হলে আউটপুট ১ হয়।"},
            "XNOR": {"title": "👯 জোড় মিল নির্দেশক (এক্স-নর গেট)", "analogy": "জোড় সংখ্যক ১ থাকলে (বা সব ০ হলে) আউটপুট ১ হয়! (যেমন ০-০, ১-১, বা ১-১-০-০)।", "rule": "জোড় সংখ্যক ইনপুট ১ হলে আউটপুট ১ হয়।"}
        }
    }

    COMB_EXPLANATIONS = {
        "EN": {
            "Half Adder": {"title": "➕ How Computers Add Single Digits", "story": "Computers count in binary! 0+0=0, 0+1=1, 1+0=1. But when adding 1+1=2, binary 2 is written as '10'. So Sum becomes 0 and Carry becomes 1!"},
            "Full Adder": {"title": "➕➕ Column Addition with Carry Input", "story": "Just like doing long addition in school math on paper when you carry a 1 over to the next column! Adds Input A + Input B + Carry In."},
            "4-Bit Ripple Carry Adder": {"title": "🚀 4-Column High-Speed Calculator", "story": "Chains 4 Full Adders side-by-side! It adds 4-bit binary numbers (up to 15 + 15 = 30) faster than the blink of an eye!"},
            "4-Bit ALU (Arithmetic Logic Unit)": {"title": "💻 The CPU Core Calculation Engine", "story": "The heart of every computer processor! Performs ADD, SUB, AND, OR operations and updates CPU status flags (Z, C, V, S)."},
            "2:1 Multiplexer (MUX)": {"title": "🚂 The Railroad Track Switcher", "story": "Imagine two train tracks (Input I0 and Input I1) merging into 1 main track. The Select switch chooses which train gets to pass through!"},
            "2-to-4 Decoder": {"title": "🔑 The Secret Code Keypad", "story": "You type in a 2-bit secret code (00, 01, 10, or 11), and the decoder lights up EXACTLY 1 out of 4 light bulbs corresponding to your code!"},
            "SR Latch": {"title": "🧠 The Computer's Memory Cell", "story": "How a computer remembers things! Press Set (S=1) to save a 1 in memory. Even if you let go of the button, it REMEMBERS it until you press Reset!"}
        },
        "BN": {
            "Half Adder": {"title": "➕ কম্পিউটার যেভাবে ১-বিটের সংখ্যা যোগ করে", "story": "কম্পিউটার বাইনারিতে গণনা করে! ০+০=০, ০+১=১, ১+০=১। কিন্তু ১+১=২ হলে বাইনারিতে ২ কে লেখা হয় '১০', তাই সাম (Sum) হয় ০ এবং ক্যারি (Carry) হয় ১!"},
            "Full Adder": {"title": "➕➕ ক্যারি ইনপুটসহ ৩টি সংখ্যার যোগক", "story": "খাতায় বড় সংখ্যা যোগ করার সময় যেমন উপরের ১ পরের কলামে ক্যারি নেওয়া হয়! এটি সংখ্যা A + সংখ্যা B + আগের কলামের ক্যারি (Cin) যোগ করে।"},
            "4-Bit Ripple Carry Adder": {"title": "🚀 ৪-কলামের দ্রুতগামী ক্যালকুলেটর", "story": "৪টি ফুল অ্যাডার পাশাপাশি যুক্ত থাকে! এটি মুহূর্তেই যেকোনো ৪-বিটের বাইনারি সংখ্যা (১৫ + ১৫ = ৩০ পর্যন্ত) নিখুঁতভাবে যোগ করে ফেলে।"},
            "4-Bit ALU (Arithmetic Logic Unit)": {"title": "💻 সিপিইউ এর মূল গণনাকারী ইঞ্জিন", "story": "যেকোনো প্রসেসরের হৃৎপিন্ড! এটি যোগ, বিয়োগ, অ্যান্ড, অর অপারেশন সম্পন্ন করে এবং ফ্লাগ মেমোরি (Z, C, V, S) আপডেট করে।"},
            "2:1 Multiplexer (MUX)": {"title": "🚂 রেললাইন ট্রাফিক সুইচার", "story": "২টি রেললাইন (ইনপুট I0 ও I1) ১টি মূল লাইনে মিশেছে। সিলেক্ট (Select) সুইচ ঠিক করে কোন ট্রেনটি মূল লাইনে যাওয়ার অনুমতি পাবে!"},
            "2-to-4 Decoder": {"title": "🔑 গোপন কোডের কিপ্যাড", "story": "আপনি ২-বিটের গোপন কোড (০০, ০১, ১০, বা ১১) টাইপ করবেন, আর ডিকডারটি ৪টি লাইট বাল্বের মধ্যে ঠিক ১টি অন করে সংকেত দেবে!"},
            "SR Latch": {"title": "🧠 কম্পিউটারের ক্ষুদ্রতম মেমোরি সেল", "story": "কম্পিউটার যেভাবে তথ্য মনে রাখে! সেট (Set S=1) চাপলে ১ মেমোরিতে জমা হয়ে যায়। বোতাম ছেড়ে দিলেও এটি মনে রাখে, যতক্ষণ না রিসেট (Reset R=1) চাপা হয়।"}
        }
    }

    IC_CHIPS = {
        "7400": {"name": "7400 Quad 2-Input NAND Gate", "type": "NAND", "pins": 14, "gates": 4, "part": "SN7400N"},
        "7402": {"name": "7402 Quad 2-Input NOR Gate", "type": "NOR", "pins": 14, "gates": 4, "part": "SN7402N"},
        "7404": {"name": "7404 Hex Inverter (NOT Gate)", "type": "NOT", "pins": 14, "gates": 6, "part": "SN7404N"},
        "7408": {"name": "7408 Quad 2-Input AND Gate", "type": "AND", "pins": 14, "gates": 4, "part": "SN7408N"},
        "7432": {"name": "7432 Quad 2-Input OR Gate", "type": "OR", "pins": 14, "gates": 4, "part": "SN7432N"},
        "7486": {"name": "7486 Quad 2-Input XOR Gate", "type": "XOR", "pins": 14, "gates": 4, "part": "SN7486N"}
    }

    CMOS_TRANSISTORS = {
        "NOT": 2, "NAND": 4, "NOR": 4, "AND": 6, "OR": 6, "XOR": 12, "XNOR": 12
    }

    def __init__(self, root):
        self.root = root
        self.root.title("GateFlow 2.0 Ultimate: Digital Logic & Computer Architecture Suite")
        self.root.geometry("1400x900")
        self.root.minsize(1100, 740)
        
        # Language & Theme selection
        self.current_lang = "EN"
        self.current_theme_name = "Cyberpunk Dark"
        self.colors = self.THEMES[self.current_theme_name]
        self._apply_ctk_theme()

        # Canvas widget references initialized to None
        self.single_canvas = None
        self.comb_canvas = None
        self.kmap_grid_canvas = None
        self.ic_canvas = None
        self.timing_canvas = None
        self.cpu_canvas = None
        self.fsm_canvas = None
        self.ieee_canvas = None

        # Data variables for Single Gate
        self.single_gate_var = tk.StringVar(value="AND")
        self.single_num_inputs = tk.IntVar(value=2)
        self.single_input_vars = [tk.BooleanVar(value=False) for _ in range(4)]
        
        # Combinational Circuits & ALU variables
        self.comb_circuit_var = tk.StringVar(value="Half Adder")
        self.alu_op_var = tk.StringVar(value="ADD")
        self.comb_input_vars = {
            "A": tk.BooleanVar(value=False),
            "B": tk.BooleanVar(value=False),
            "Cin": tk.BooleanVar(value=False),
            "Sel": tk.BooleanVar(value=False),
            "En": tk.BooleanVar(value=True),
            "A0": tk.BooleanVar(value=True), "A1": tk.BooleanVar(value=False), "A2": tk.BooleanVar(value=True), "A3": tk.BooleanVar(value=False),
            "B0": tk.BooleanVar(value=True), "B1": tk.BooleanVar(value=True), "B2": tk.BooleanVar(value=False), "B3": tk.BooleanVar(value=False),
        }

        # 7400 IC Chip Interactive Switches for ALL 4 Gates
        self.ic_switches = {
            "G1_A": tk.BooleanVar(value=False), "G1_B": tk.BooleanVar(value=False),
            "G2_A": tk.BooleanVar(value=False), "G2_B": tk.BooleanVar(value=False),
            "G3_A": tk.BooleanVar(value=False), "G3_B": tk.BooleanVar(value=False),
            "G4_A": tk.BooleanVar(value=False), "G4_B": tk.BooleanVar(value=False)
        }
        
        # Oscilloscope Data & Circuit Source Variables
        self.timing_target_var = tk.StringVar(value="Single Gate: AND")
        self.clock_freq_hz = tk.DoubleVar(value=1.0)
        self.custom_tpd_ns = tk.DoubleVar(value=9.0)
        self.custom_tsu_ns = tk.DoubleVar(value=3.0)
        self.custom_th_ns = tk.DoubleVar(value=2.0)
        
        self.master_clk_state = False  # Master CLK (0 -> 1 -> 0 -> 1)
        self.d_flip_flop_q = False     # Sequential D Flip-Flop Memory State
        self.counter_4bit_val = 0      # Sequential 4-Bit Binary Counter State (0..15)
        self.timing_history = []
        self.time_step_count = 0
        self.auto_clock_running = False
        self.auto_clock_job = None
        
        # Quiz state variables
        self.quiz_score = 0
        self.quiz_streak = 0
        self.quiz_total = 0
        self.current_quiz_question = None

        # 8-Bit CPU SAP-1 Architecture State Variables
        self.cpu_pc = 0             # 4-Bit Program Counter (0..15)
        self.cpu_mar = 0            # Memory Address Register
        self.cpu_ram = [
            0x1E,  # 0000: LDA 14 (Load RAM[14] into ACC)
            0x2F,  # 0001: ADD 15 (Add RAM[15] to ACC)
            0xE0,  # 0010: OUT    (Output ACC to Display)
            0xF0,  # 0011: HLT    (Halt Execution)
            0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
            14,    # 1110 (14): Data 14
            28     # 1111 (15): Data 28
        ]
        self.cpu_ir = 0             # 8-Bit Instruction Register
        self.cpu_acc = 0            # 8-Bit Accumulator
        self.cpu_b_reg = 0          # 8-Bit B Register
        self.cpu_out_reg = 0        # 8-Bit Output Register
        self.cpu_bus = 0            # 8-Bit Central Data Bus
        self.cpu_stage = "FETCH_T1" # FETCH_T1, FETCH_T2, FETCH_T3, EXEC_T4, EXEC_T5, EXEC_T6
        self.cpu_is_halted = False
        self.cpu_auto_running = False
        self.cpu_auto_job = None
        self.cpu_active_bus_route = None # (source_name, dest_name, val_bytes)

        # Sequential Logic & FSM State Variables
        self.fsm_mode_var = tk.StringVar(value="4-Bit SISO Shift Register")
        self.fsm_bits = [False, False, False, False] # Q0, Q1, Q2, Q3
        self.fsm_serial_in = tk.BooleanVar(value=True)
        self.fsm_state = "S0"       # FSM Sequence Detector State (S0, S1, S2, S3)
        self.fsm_last_transition = None # (from_state, to_state, bit_in, out_z)

        # Build UI layout
        self.setup_fonts()
        self.create_main_layout()
        self._setup_shortcuts()

    def _apply_ctk_theme(self):
        ctk.set_appearance_mode(self.colors["mode"])
        ctk.set_default_color_theme("blue")

    def setup_fonts(self):
        font_family = "Segoe UI"
        self.fonts = {
            "title": (font_family, 20, "bold"),
            "subtitle": (font_family, 14, "bold"),
            "body": (font_family, 11),
            "body_bold": (font_family, 11, "bold"),
            "small": (font_family, 9),
            "mono": ("Consolas", 11),
            "mono_bold": ("Consolas", 12, "bold"),
            "header": (font_family, 22, "bold")
        }

    def create_main_layout(self):
        # Reset Canvas Handles before creating new widgets
        self.single_canvas = None
        self.comb_canvas = None
        self.kmap_grid_canvas = None
        self.ic_canvas = None
        self.timing_canvas = None
        self.cpu_canvas = None
        self.fsm_canvas = None
        self.ieee_canvas = None

        # Top Header Bar
        header_frame = ctk.CTkFrame(
            self.root,
            fg_color=self.colors["bg_card"],
            height=68,
            corner_radius=0,
            border_width=1,
            border_color=self.colors["card_border"]
        )
        header_frame.pack(fill="x", side="top")
        header_frame.pack_propagate(False)

        # Branding
        logo_box = ctk.CTkFrame(header_frame, fg_color="transparent")
        logo_box.pack(side="left", padx=20)

        title_text = "⚡ GateFlow 2.0" if self.current_lang == "EN" else "⚡ গেটফ্লো ২.০"
        sub_text = f" | {gateflow_engine_bridge.get_engine_info()}"

        title_label = ctk.CTkLabel(
            logo_box,
            text=title_text,
            font=self.fonts["header"],
            text_color=self.colors["accent_primary"]
        )
        title_label.pack(side="left")

        subtitle_label = ctk.CTkLabel(
            logo_box,
            text=sub_text,
            font=self.fonts["body"],
            text_color=self.colors["text_muted"]
        )
        subtitle_label.pack(side="left", padx=5)

        # Language & Theme Dropdowns
        controls_box = ctk.CTkFrame(header_frame, fg_color="transparent")
        controls_box.pack(side="right", padx=15)

        # Language Toggle
        ctk.CTkLabel(controls_box, text="🌐", font=self.fonts["subtitle"]).pack(side="left", padx=(0, 2))
        self.lang_dropdown = ctk.CTkOptionMenu(
            controls_box,
            values=["English", "বাংলা"],
            command=self.change_app_language,
            width=110,
            height=32,
            corner_radius=8,
            fg_color=self.colors["bg_dark"],
            button_color=self.colors["card_border"],
            text_color=self.colors["text"]
        )
        self.lang_dropdown.set("English" if self.current_lang == "EN" else "বাংলা")
        self.lang_dropdown.pack(side="left", padx=8)

        # Theme Dropdown
        ctk.CTkLabel(controls_box, text="🎨 Theme:", font=self.fonts["body_bold"], text_color=self.colors["text_muted"]).pack(side="left", padx=(10, 5))
        self.header_theme_dropdown = ctk.CTkOptionMenu(
            controls_box,
            values=list(self.THEMES.keys()),
            command=self.change_app_theme,
            width=150,
            height=32,
            corner_radius=8,
            fg_color=self.colors["bg_dark"],
            button_color=self.colors["card_border"],
            text_color=self.colors["text"]
        )
        self.header_theme_dropdown.set(self.current_theme_name)
        self.header_theme_dropdown.pack(side="left", padx=5)

        reset_btn_text = "🔄 Reset All" if self.current_lang == "EN" else "🔄 রিসেট"
        reset_btn = ctk.CTkButton(
            header_frame,
            text=reset_btn_text,
            width=100,
            height=32,
            fg_color=self.colors["error"],
            hover_color=self.colors["accent_secondary"],
            text_color="#FFFFFF",
            font=self.fonts["body_bold"],
            corner_radius=8,
            command=self.reset_all_simulations
        )
        reset_btn.pack(side="right", padx=10)

        # Main Segmented Tab View Container
        self.tabview = ctk.CTkTabview(
            self.root,
            command=self.on_tab_changed,
            fg_color=self.colors["bg_dark"],
            segmented_button_fg_color=self.colors["bg_card"],
            segmented_button_selected_color=self.colors["accent_primary"],
            segmented_button_unselected_color=self.colors["bg_card"],
            text_color=self.colors["text"],
            corner_radius=12
        )
        self.tabview.pack(fill="both", expand=True, padx=15, pady=10)

        # Bilingual Tab Titles
        t_single = "⚡ Single Gate" if self.current_lang == "EN" else "⚡ সিঙ্গেল গেট"
        t_comb = "🎛️ Combinational" if self.current_lang == "EN" else "🎛️ কম্বিনেশনাল"
        t_kmap = "🧩 Expression & K-Map" if self.current_lang == "EN" else "🧩 কে-ম্যাপ"
        t_ic = "🔌 7400 IC Chips" if self.current_lang == "EN" else "🔌 ৭৪০০ আইসি"
        t_timing = "📈 Oscilloscope" if self.current_lang == "EN" else "📈 অসিলোস্কোপ"
        t_cpu = "🖥️ 8-Bit CPU Architecture" if self.current_lang == "EN" else "🖥️ ৮-বিট প্রসেসর"
        t_fsm = "🔄 Sequential & FSM" if self.current_lang == "EN" else "🔄 সিক্যুয়েন্সিয়াল ও এফএসএম"
        t_ieee = "🔢 IEEE 754 & Converter" if self.current_lang == "EN" else "🔢 আইইইই ৭৫৪ কনভার্টার"
        t_quiz = "🏆 Student Quiz" if self.current_lang == "EN" else "🏆 কুইজ"
        t_ref = "📚 Cheat Sheet" if self.current_lang == "EN" else "📚 চিট শিট"

        # Create Tabs
        self.tab_single = self.tabview.add(t_single)
        self.tab_comb = self.tabview.add(t_comb)
        self.tab_kmap = self.tabview.add(t_kmap)
        self.tab_ic = self.tabview.add(t_ic)
        self.tab_timing = self.tabview.add(t_timing)
        self.tab_cpu = self.tabview.add(t_cpu)
        self.tab_fsm = self.tabview.add(t_fsm)
        self.tab_ieee = self.tabview.add(t_ieee)
        self.tab_quiz = self.tabview.add(t_quiz)
        self.tab_ref = self.tabview.add(t_ref)

        # Build each tab's UI
        self.build_tab_single_gate()
        self.build_tab_combinational()
        self.build_tab_kmap()
        self.build_tab_ic_chips()
        self.build_tab_timing()
        self.build_tab_cpu_architecture()
        self.build_tab_sequential_fsm()
        self.build_tab_ieee_converter()
        self.build_tab_quiz()
        self.build_tab_reference()

    def create_scrollable_canvas(self, parent_frame, canvas_width=1000, canvas_height=600):
        """Helper to create a Canvas wrapped with dual Horizontal and Vertical scrollbars"""
        container = ctk.CTkFrame(parent_frame, fg_color="transparent")
        container.pack(fill="both", expand=True)

        canvas = tk.Canvas(container, bg=self.colors["bg_canvas"], highlightthickness=0)
        
        v_scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
        h_scrollbar = ttk.Scrollbar(container, orient="horizontal", command=canvas.xview)

        canvas.configure(xscrollcommand=h_scrollbar.set, yscrollcommand=v_scrollbar.set)

        v_scrollbar.pack(side="right", fill="y")
        h_scrollbar.pack(side="bottom", fill="x")
        canvas.pack(side="left", fill="both", expand=True)

        return canvas

    def on_tab_changed(self, selected_tab=None):
        if selected_tab is None:
            selected_tab = self.tabview.get()

        self.root.update_idletasks()

        if "Single" in selected_tab or "সিঙ্গেল" in selected_tab:
            self.redraw_single_gate()
        elif "Combinational" in selected_tab or "কম্বিনেশনাল" in selected_tab:
            self.update_comb_inputs_ui()
        elif "K-Map" in selected_tab or "কে-ম্যাপ" in selected_tab:
            self.solve_custom_expression()
        elif "IC" in selected_tab or "আইসি" in selected_tab:
            self.redraw_ic_chip_pinout()
        elif "Oscilloscope" in selected_tab or "অসিলোস্কোপ" in selected_tab:
            self.redraw_timing_oscilloscope()
        elif "CPU" in selected_tab or "প্রসেসর" in selected_tab:
            self.redraw_cpu_architecture()
        elif "Sequential" in selected_tab or "সিক্যুয়েন্সিয়াল" in selected_tab:
            self.redraw_fsm_circuit()
        elif "IEEE" in selected_tab or "কনভার্টার" in selected_tab:
            self.convert_ieee_754()
        elif "Quiz" in selected_tab or "কুইজ" in selected_tab:
            pass
        elif "Cheat" in selected_tab or "চিট" in selected_tab:
            self.populate_cheat_sheet_content()

    def change_app_language(self, choice):
        self.current_lang = "BN" if choice == "বাংলা" else "EN"
        self.setup_fonts()
        
        # Stop active timers before destroying widgets
        if self.auto_clock_running and self.auto_clock_job:
            self.root.after_cancel(self.auto_clock_job)
            self.auto_clock_running = False
        if self.cpu_auto_running and self.cpu_auto_job:
            self.root.after_cancel(self.cpu_auto_job)
            self.cpu_auto_running = False

        for widget in self.root.winfo_children():
            widget.destroy()
            
        self.create_main_layout()

    def draw_canvas_grid(self, canvas, w, h):
        """Modern High-Tech CAD Dot-Matrix PCB Grid System"""
        dot_color = self.colors["canvas_grid"]
        step = 24
        for x in range(12, w, step):
            for y in range(12, h, step):
                canvas.create_oval(x - 1, y - 1, x + 1, y + 1, fill=dot_color, outline="")

    # =========================================================================
    # TAB 1: SINGLE GATE SIMULATOR
    # =========================================================================
    def build_tab_single_gate(self):
        container = ctk.CTkFrame(self.tab_single, fg_color="transparent")
        container.pack(fill="both", expand=True)

        left_panel = ctk.CTkScrollableFrame(container, width=320, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        left_panel.pack(side="left", fill="both", padx=(0, 12), pady=5)

        lbl_cfg = "Gate Configuration" if self.current_lang == "EN" else "গেট কনফিগারেশন"
        ctk.CTkLabel(left_panel, text=lbl_cfg, font=self.fonts["subtitle"], text_color=self.colors["text"]).pack(pady=(18, 12))

        lbl_type = "Logic Gate Type:" if self.current_lang == "EN" else "লজিক গেটের ধরন:"
        ctk.CTkLabel(left_panel, text=lbl_type, font=self.fonts["body_bold"], text_color=self.colors["text_secondary"]).pack(anchor="w", padx=20)
        
        self.single_gate_dropdown = ctk.CTkOptionMenu(
            left_panel,
            values=self.GATE_TYPES,
            variable=self.single_gate_var,
            command=self.on_single_gate_changed,
            width=260,
            height=36,
            corner_radius=8,
            fg_color=self.colors["bg_dark"],
            button_color=self.colors["accent_primary"],
            button_hover_color=self.colors["accent_hover"],
            text_color=self.colors["text"]
        )
        self.single_gate_dropdown.pack(pady=(6, 18), padx=20)

        self.single_input_count_frame = ctk.CTkFrame(left_panel, fg_color="transparent")
        self.single_input_count_frame.pack(fill="x", padx=20, pady=5)
        
        lbl_in = "Inputs:" if self.current_lang == "EN" else "ইনপুট সংখ্যা:"
        ctk.CTkLabel(self.single_input_count_frame, text=lbl_in, font=self.fonts["body_bold"], text_color=self.colors["text_secondary"]).pack(side="left")
        
        self.single_radio_btns = []
        for n in [2, 3, 4]:
            rb = ctk.CTkRadioButton(
                self.single_input_count_frame,
                text=str(n),
                variable=self.single_num_inputs,
                value=n,
                width=50,
                fg_color=self.colors["accent_primary"],
                command=self.update_single_inputs_ui
            )
            rb.pack(side="left", padx=5)
            self.single_radio_btns.append(rb)

        self.single_input_switches_frame = ctk.CTkFrame(left_panel, fg_color="transparent")
        self.single_input_switches_frame.pack(fill="x", padx=20, pady=12)

        # CMOS Transistor Count Badge
        self.cmos_badge = ctk.CTkFrame(left_panel, fg_color=self.colors["bg_dark"], corner_radius=8, border_width=1, border_color=self.colors["card_border"])
        self.cmos_badge.pack(fill="x", padx=20, pady=8)

        self.cmos_label = ctk.CTkLabel(
            self.cmos_badge,
            text="CMOS Transistors: 6 (3 PMOS + 3 NMOS)",
            font=self.fonts["small"],
            text_color=self.colors["accent_primary"]
        )
        self.cmos_label.pack(padx=10, pady=6)

        actions_frame = ctk.CTkFrame(left_panel, fg_color="transparent")
        actions_frame.pack(fill="x", padx=20, pady=12, side="bottom")

        lbl_tt = "📋 Show Truth Table" if self.current_lang == "EN" else "📋 ট্রুথ টেবিল দেখুন"
        ctk.CTkButton(
            actions_frame,
            text=lbl_tt,
            command=self.show_single_truth_table_modal,
            width=260,
            height=38,
            fg_color=self.colors["accent_secondary"],
            hover_color=self.colors["accent_hover"],
            font=self.fonts["body_bold"],
            corner_radius=8
        ).pack(pady=5)

        lbl_univ = "🌐 Universal Gate View" if self.current_lang == "EN" else "🌐 সার্বজনীন গেট রূপান্তর"
        ctk.CTkButton(
            actions_frame,
            text=lbl_univ,
            command=self.show_universal_gate_modal,
            width=260,
            height=38,
            fg_color=self.colors["accent_tertiary"],
            text_color="#000000" if self.colors["mode"] == "light" else "#0B0717",
            font=self.fonts["body_bold"],
            corner_radius=8
        ).pack(pady=5)

        right_panel = ctk.CTkScrollableFrame(container, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        right_panel.pack(side="right", fill="both", expand=True, pady=5)

        viz_header = ctk.CTkFrame(right_panel, fg_color="transparent")
        viz_header.pack(fill="x", padx=22, pady=14)

        self.single_circuit_title = ctk.CTkLabel(viz_header, text="AND Gate Circuit Visualizer", font=self.fonts["title"], text_color=self.colors["text"])
        self.single_circuit_title.pack(side="left")

        formula_badge = ctk.CTkFrame(viz_header, fg_color=self.colors["bg_dark"], corner_radius=8, border_width=1, border_color=self.colors["card_border"])
        formula_badge.pack(side="right")
        
        self.single_boolean_label = ctk.CTkLabel(
            formula_badge,
            text="Y = A • B",
            font=self.fonts["mono_bold"],
            text_color=self.colors["accent_primary"]
        )
        self.single_boolean_label.pack(padx=14, pady=6)

        # Clean Spacious Canvas (Height 360px - NO squishing, NO double scrollbars!)
        self.single_canvas = tk.Canvas(right_panel, height=360, bg=self.colors["bg_canvas"], highlightthickness=0)
        self.single_canvas.pack(fill="x", padx=12, pady=6)
        self.single_canvas.bind("<Button-1>", self.on_single_canvas_click)
        self.single_canvas.bind("<Configure>", lambda e: self.redraw_single_gate())

        # Class 6 Easy Explanation Box
        self.single_kids_box = ctk.CTkFrame(right_panel, fg_color=self.colors["bg_dark"], corner_radius=12, border_width=1, border_color=self.colors["card_border"])
        self.single_kids_box.pack(fill="x", padx=18, pady=(0, 8))

        lbl_easy = "💡 Easy Explanation (Class 6 Level)" if self.current_lang == "EN" else "💡 সহজ ব্যাখ্যা (ক্লাস ৬ লেভেল)"
        self.single_kids_title = ctk.CTkLabel(self.single_kids_box, text=lbl_easy, font=self.fonts["body_bold"], text_color=self.colors["accent_primary"])
        self.single_kids_title.pack(anchor="w", padx=16, pady=(8, 2))

        self.single_kids_text = ctk.CTkLabel(self.single_kids_box, text="Analogy text...", font=self.fonts["body"], text_color=self.colors["text"], justify="left", wraplength=700)
        self.single_kids_text.pack(anchor="w", padx=16, pady=(0, 8))

        # Result Bar displaying Clean Binary Signal
        result_bar = ctk.CTkFrame(right_panel, fg_color=self.colors["bg_dark"], height=52, corner_radius=12, border_width=1, border_color=self.colors["card_border"])
        result_bar.pack(fill="x", padx=18, pady=(0, 12))

        lbl_calc = "Calculated Output Y:" if self.current_lang == "EN" else "হিসাবকৃত আউটপুট Y:"
        ctk.CTkLabel(result_bar, text=lbl_calc, font=self.fonts["subtitle"], text_color=self.colors["text"]).pack(side="left", padx=20)
        
        self.single_result_val_label = ctk.CTkLabel(result_bar, text="0", font=("Consolas", 24, "bold"), text_color=self.colors["warning"])
        self.single_result_val_label.pack(side="left", padx=10)

        self.single_result_state_label = ctk.CTkLabel(result_bar, text="(Logic 0 / 0.0V LOW Signal)", font=self.fonts["mono_bold"], text_color=self.colors["text_muted"])
        self.single_result_state_label.pack(side="left")

        self.update_single_inputs_ui()

    def on_single_gate_changed(self, choice):
        if choice == "NOT":
            self.single_num_inputs.set(1)
            for rb in self.single_radio_btns:
                rb.configure(state="disabled")
        else:
            if self.single_num_inputs.get() == 1:
                self.single_num_inputs.set(2)
            for rb in self.single_radio_btns:
                rb.configure(state="normal")

        self.update_single_inputs_ui()

    def on_single_input_toggle(self):
        """Called when an input switch is toggled via GUI side panel or canvas click"""
        self.redraw_single_gate()
        num_in = self.single_num_inputs.get()
        inputs = [self.single_input_vars[i].get() for i in range(num_in)]
        gate_type = self.single_gate_var.get()
        output = self.evaluate_gate(gate_type, inputs)
        # Log 1 timing tick ONLY on explicit user interaction
        self.record_timing_step(inputs, output)

    def update_single_inputs_ui(self):
        for widget in self.single_input_switches_frame.winfo_children():
            widget.destroy()

        gate_type = self.single_gate_var.get()
        num_in = self.single_num_inputs.get()

        for i in range(num_in):
            row = ctk.CTkFrame(self.single_input_switches_frame, fg_color="transparent")
            row.pack(fill="x", pady=6)

            lbl_text = f"Input {chr(65+i)}:" if self.current_lang == "EN" else f"ইনপুট {chr(65+i)}:"
            ctk.CTkLabel(row, text=lbl_text, font=self.fonts["body_bold"], text_color=self.colors["text"]).pack(side="left")

            sw = ctk.CTkSwitch(
                row,
                text="",
                variable=self.single_input_vars[i],
                command=self.on_single_input_toggle,
                progress_color=self.colors["accent_primary"],
                width=45
            )
            sw.pack(side="right")

        # Update CMOS Transistor Count Badge
        base_count = self.CMOS_TRANSISTORS.get(gate_type, 4)
        total_cmos = base_count * (num_in // 2 if num_in > 2 else 1)
        half_cmos = total_cmos // 2
        cmos_txt = f"CMOS Transistors: {total_cmos} ({half_cmos} PMOS + {half_cmos} NMOS)" if self.current_lang == "EN" else f"সিএমওএস ট্রানজিস্টর সংখ্যা: {total_cmos}টি ({half_cmos} PMOS + {half_cmos} NMOS)"
        self.cmos_label.configure(text=cmos_txt)

        self.redraw_single_gate()

    def redraw_single_gate(self):
        """Dynamic Scaled Logic Gate Rendering with Clean Binary Labels"""
        if not self.single_canvas or not self.single_canvas.winfo_exists():
            return

        self.single_canvas.delete("all")
        self.root.update_idletasks()
        cw = max(self.single_canvas.winfo_width(), 900)
        ch = max(self.single_canvas.winfo_height(), 500)

        # Update Canvas Scrollregion
        self.single_canvas.configure(scrollregion=(0, 0, cw, ch))

        self.draw_canvas_grid(self.single_canvas, cw, ch)

        gate_type = self.single_gate_var.get()
        num_in = self.single_num_inputs.get()
        inputs = [self.single_input_vars[i].get() for i in range(num_in)]
        output = self.evaluate_gate(gate_type, inputs)

        title_txt = f"{gate_type} Gate Simulator ({num_in}-Input)" if self.current_lang == "EN" else f"{gate_type} গেট সিমুলেটর ({num_in}-ইনপুট)"
        self.single_circuit_title.configure(text=title_txt)
        self.single_boolean_label.configure(text=self.get_boolean_expression(gate_type, num_in))

        # Update Class 6 Easy Explanation Box
        lang_dict = self.GATE_EXPLANATIONS[self.current_lang]
        info = lang_dict.get(gate_type, {"title": gate_type, "analogy": "", "rule": ""})
        lbl_easy_hdr = "💡 Easy Explanation:" if self.current_lang == "EN" else "💡 সহজ ব্যাখ্যা:"
        lbl_rule = "Rule:" if self.current_lang == "EN" else "মূল নিয়ম:"

        self.single_kids_title.configure(text=f"{lbl_easy_hdr} {info['title']}")
        self.single_kids_text.configure(text=f"{info['analogy']}\n\n{lbl_rule} {info['rule']}")

        out_bin = f"{int(output)}"
        self.single_result_val_label.configure(
            text=out_bin,
            text_color=self.colors["success"] if output else self.colors["warning"]
        )

        st_txt = (f"(Logic 1 / +5.0V HIGH Signal)" if output else f"(Logic 0 / 0.0V LOW Signal)") if self.current_lang == "EN" else (f"(লজিক ১ / +৫.০V হাই সিগন্যাল)" if output else f"(লজিক ০ / ০.০V লো সিগন্যাল)")
        self.single_result_state_label.configure(
            text=st_txt,
            text_color=self.colors["success"] if output else self.colors["warning"]
        )

        cx, cy = cw // 2 - 10, ch // 2

        # Dynamically scale gate height based on number of inputs
        gate_h = 35 if num_in <= 2 else (55 if num_in == 3 else 75)
        gate_w = 40

        input_y_positions = []
        if num_in == 1:
            input_y_positions = [cy]
        elif num_in == 2:
            input_y_positions = [cy - 22, cy + 22]
        elif num_in == 3:
            input_y_positions = [cy - 44, cy, cy + 44]
        elif num_in == 4:
            input_y_positions = [cy - 60, cy - 20, cy + 20, cy + 60]

        # Draw Scaled Logic Gate Symbol
        self.draw_gate_symbol_scaled(self.single_canvas, gate_type, cx, cy, gate_w, gate_h, self.colors["accent_primary"])

        gate_in_x = cx - gate_w  # Left edge terminal of gate

        for i, y_pos in enumerate(input_y_positions):
            val = inputs[i]
            wire_clr = self.colors["wire_active"] if val else self.colors["wire_inactive"]

            # Draw Glow Wire and Main Signal Wire precisely into gate terminal
            if val:
                self.single_canvas.create_line(cx - 200, y_pos, gate_in_x, y_pos, fill=self.colors["wire_active_glow"], width=8, capstyle=tk.ROUND)
            self.single_canvas.create_line(cx - 200, y_pos, gate_in_x, y_pos, fill=wire_clr, width=4, capstyle=tk.ROUND)
            
            # Terminal Junction Dot where wire meets gate symbol
            junc_clr = self.colors["success"] if val else self.colors["accent_primary"]
            self.single_canvas.create_oval(gate_in_x - 4, y_pos - 4, gate_in_x + 4, y_pos + 4, fill=junc_clr, outline="")

            # Draw 3D Glowing LED Input Node with Clean Binary Subtext
            self.draw_3d_led_node(self.single_canvas, cx - 200, y_pos, val, f"{chr(65+i)}", is_input=True, tag=f"input_node_{i}")

            if val:
                self._draw_signal_particles(cx - 190, y_pos, gate_in_x - 10, y_pos)

        # Output Terminal Pin
        out_x_start = cx + gate_w + 12 if gate_type in ["NAND", "NOR", "XNOR", "NOT"] else cx + gate_w
        out_wire_clr = self.colors["wire_active"] if output else self.colors["wire_inactive"]

        if output:
            self.single_canvas.create_line(out_x_start, cy, cx + 200, cy, fill=self.colors["wire_active_glow"], width=8, capstyle=tk.ROUND)
        self.single_canvas.create_line(out_x_start, cy, cx + 200, cy, fill=out_wire_clr, width=4, capstyle=tk.ROUND)

        # Draw 3D Glowing Output LED Bulb
        self.draw_3d_led_node(self.single_canvas, cx + 215, cy, output, "Y", is_input=False)

        if output:
            self._draw_signal_particles(out_x_start, cy, cx + 200, cy)

    def draw_gate_symbol_scaled(self, canvas, gate_type, cx, cy, gw, gh, color):
        """Dynamic Scaled IEEE Logic Gate Symbol Renderer for 1-4 Inputs"""
        if not canvas or not canvas.winfo_exists():
            return
        base_type = gate_type.replace("N", "") if gate_type in ["NAND", "NOR", "XNOR"] else gate_type
        is_inverted = gate_type in ["NAND", "NOR", "NOT", "XNOR"]
        fill_color = self.colors["gate_fill"]

        if base_type == "AND":
            canvas.create_rectangle(cx - gw, cy - gh, cx, cy + gh, fill=fill_color, outline="")
            canvas.create_arc(cx - gw, cy - gh, cx + gw, cy + gh, start=-90, extent=180, fill=fill_color, outline="", style=tk.PIESLICE)
            canvas.create_line(cx - gw, cy - gh, cx - gw, cy + gh, fill=color, width=3)
            canvas.create_line(cx - gw, cy - gh, cx, cy - gh, fill=color, width=3)
            canvas.create_line(cx - gw, cy + gh, cx, cy + gh, fill=color, width=3)
            canvas.create_arc(cx - gw, cy - gh, cx + gw, cy + gh, start=-90, extent=180, style="arc", outline=color, width=3)

        elif base_type == "OR":
            pts = [cx - gw, cy - gh, cx - gw//2, cy - gh, cx + gw//2, cy - gh//2, cx + gw, cy, cx + gw//2, cy + gh//2, cx - gw//2, cy + gh, cx - gw, cy + gh, cx - gw + 15, cy]
            canvas.create_polygon(pts, smooth=True, fill=fill_color, outline=color, width=3)
            canvas.create_arc(cx - gw - 15, cy - gh, cx - gw + 15, cy + gh, start=-90, extent=180, style="arc", outline=color, width=3)

        elif base_type == "XOR":
            canvas.create_arc(cx - gw - 25, cy - gh, cx - gw - 5, cy + gh, start=-90, extent=180, style="arc", outline=color, width=3)
            pts = [cx - gw, cy - gh, cx - gw//2, cy - gh, cx + gw//2, cy - gh//2, cx + gw, cy, cx + gw//2, cy + gh//2, cx - gw//2, cy + gh, cx - gw, cy + gh, cx - gw + 15, cy]
            canvas.create_polygon(pts, smooth=True, fill=fill_color, outline=color, width=3)

        elif base_type == "NOT":
            pts = [cx - gw, cy - gh, cx + gw, cy, cx - gw, cy + gh]
            canvas.create_polygon(pts, fill=fill_color, outline=color, width=3)

        if is_inverted:
            b_x = cx + gw + 8 if base_type != "NOT" else cx + gw + 6
            canvas.create_oval(b_x - 6, cy - 6, b_x + 6, cy + 6, fill=self.colors["bg_canvas"], outline=color, width=2)

    def draw_3d_led_node(self, canvas, x, y, state, label, is_input=True, tag=None):
        """High-Tech 3D Glowing LED Status Bulb Rendering Engine with Clean Binary Subtext"""
        t_name = tag if tag else ""

        if state: # HIGH / Logic 1
            canvas.create_oval(x - 22, y - 22, x + 22, y + 22, fill=self.colors["wire_active_glow"], outline="", tags=(t_name, "clickable_node"))
            canvas.create_oval(x - 14, y - 14, x + 14, y + 14, fill="#0B2B18", outline=self.colors["accent_primary"], width=2, tags=(t_name, "clickable_node"))
            canvas.create_oval(x - 10, y - 10, x + 10, y + 10, fill=self.colors["success"], outline="", tags=(t_name, "clickable_node"))
            canvas.create_oval(x - 6, y - 6, x - 1, y - 1, fill="#FFFFFF", outline="", tags=(t_name, "clickable_node"))
            v_text = f"{label} = 1 (+5V)"
            clr = self.colors["success"]
        else: # LOW / Logic 0
            canvas.create_oval(x - 14, y - 14, x + 14, y + 14, fill="#1F1A28", outline=self.colors["card_border"], width=2, tags=(t_name, "clickable_node"))
            canvas.create_oval(x - 10, y - 10, x + 10, y + 10, fill=self.colors["warning"], outline="", tags=(t_name, "clickable_node"))
            canvas.create_oval(x - 6, y - 6, x - 1, y - 1, fill="#666666", outline="", tags=(t_name, "clickable_node"))
            v_text = f"{label} = 0 (0V)"
            clr = self.colors["text_muted"]

        if is_input:
            canvas.create_text(x - 24, y, text=v_text, fill=clr, font=self.fonts["mono_bold"], anchor="e", tags=(t_name, "clickable_node"))
        else:
            canvas.create_text(x + 24, y, text=v_text, fill=clr, font=self.fonts["mono_bold"], anchor="w")

    def draw_gate_symbol(self, canvas, gate_type, cx, cy, color):
        self.draw_gate_symbol_scaled(canvas, gate_type, cx, cy, 35, 30, color)

    def _draw_signal_particles(self, x1, y1, x2, y2):
        if not self.single_canvas or not self.single_canvas.winfo_exists():
            return
        for t in [0.25, 0.5, 0.75]:
            px = x1 + (x2 - x1) * t
            py = y1 + (y2 - y1) * t
            self.single_canvas.create_oval(px - 3, py - 3, px + 3, py + 3, fill=self.colors["accent_primary"], outline="")

    def on_single_canvas_click(self, event):
        if not self.single_canvas or not self.single_canvas.winfo_exists():
            return
        item = self.single_canvas.find_withtag("current")
        if item:
            tags = self.single_canvas.gettags(item[0])
            for tag in tags:
                if tag.startswith("input_node_"):
                    idx = int(tag.split("_")[-1])
                    curr = self.single_input_vars[idx].get()
                    self.single_input_vars[idx].set(not curr)
                    self.on_single_input_toggle()
                    break

    def evaluate_gate(self, gate_type, inputs):
        return gateflow_engine_bridge.evaluate_gate_native(gate_type, inputs)

    def get_boolean_expression(self, gate_type, num_in):
        vars_str = [chr(65 + i) for i in range(num_in)]
        if gate_type == "AND":
            return f"Y = {' • '.join(vars_str)}"
        elif gate_type == "OR":
            return f"Y = {' + '.join(vars_str)}"
        elif gate_type == "NOT":
            return "Y = ¬A"
        elif gate_type == "NAND":
            return f"Y = ¬({' • '.join(vars_str)})"
        elif gate_type == "NOR":
            return f"Y = ¬({' + '.join(vars_str)})"
        elif gate_type == "XOR":
            return f"Y = {' ⊕ '.join(vars_str)}"
        elif gate_type == "XNOR":
            return f"Y = ¬({' ⊕ '.join(vars_str)})"
        return "Y = 0"

    def show_single_truth_table_modal(self):
        gate = self.single_gate_var.get()
        num_in = self.single_num_inputs.get()

        modal = ctk.CTkToplevel(self.root)
        modal.title(f"{gate} Gate - Truth Table")
        modal.geometry("540x600")
        modal.configure(fg_color=self.colors["bg_dark"])
        modal.transient(self.root)
        modal.grab_set()

        lbl_hdr = f"{gate} Gate Truth Table" if self.current_lang == "EN" else f"{gate} গেট ট্রুথ টেবিল"
        ctk.CTkLabel(modal, text=lbl_hdr, font=self.fonts["title"], text_color=self.colors["text"]).pack(pady=(20, 5))
        ctk.CTkLabel(modal, text=self.get_boolean_expression(gate, num_in), font=self.fonts["mono_bold"], text_color=self.colors["accent_primary"]).pack(pady=(0, 15))

        table_frame = ctk.CTkScrollableFrame(modal, fg_color=self.colors["bg_card"], corner_radius=10)
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        out_name = "Output Y" if self.current_lang == "EN" else "আউটপুট Y"
        headers = [chr(65 + i) for i in range(num_in)] + [out_name]
        hdr_frame = ctk.CTkFrame(table_frame, fg_color=self.colors["accent_primary"], corner_radius=6)
        hdr_frame.pack(fill="x", pady=5)

        for h in headers:
            ctk.CTkLabel(hdr_frame, text=h, font=self.fonts["body_bold"], text_color="#000000" if self.colors["mode"] == "light" else "#0F0B1E").pack(side="left", expand=True, pady=8)

        rows_data = []
        for i in range(2 ** num_in):
            inputs_val = [(i >> (num_in - 1 - j)) & 1 for j in range(num_in)]
            out_val = int(self.evaluate_gate(gate, [bool(x) for x in inputs_val]))
            rows_data.append(inputs_val + [out_val])

            row_frame = ctk.CTkFrame(table_frame, fg_color=self.colors["bg_dark"] if i % 2 == 0 else self.colors["bg_canvas"])
            row_frame.pack(fill="x", pady=2)

            for idx, cell in enumerate(inputs_val + [out_val]):
                is_out = (idx == len(inputs_val))
                cell_str = str(cell)
                cell_clr = (self.colors["success"] if cell == 1 else self.colors["warning"]) if is_out else self.colors["text"]
                ctk.CTkLabel(row_frame, text=cell_str, font=self.fonts["mono_bold"], text_color=cell_clr).pack(side="left", expand=True, pady=6)

        btn_frame = ctk.CTkFrame(modal, fg_color="transparent")
        btn_frame.pack(fill="x", padx=20, pady=15)

        lbl_exp = "💾 Export CSV" if self.current_lang == "EN" else "💾 সিএসভি নামান"
        ctk.CTkButton(
            btn_frame,
            text=lbl_exp,
            command=lambda: self.export_truth_table_csv(gate, headers, rows_data),
            fg_color=self.colors["accent_primary"],
            text_color="#000000" if self.colors["mode"] == "light" else "#0F0B1E",
            font=self.fonts["body_bold"]
        ).pack(side="left", padx=5, expand=True)

        lbl_cls = "❌ Close" if self.current_lang == "EN" else "❌ বন্ধ করুন"
        ctk.CTkButton(
            btn_frame,
            text=lbl_cls,
            command=modal.destroy,
            fg_color=self.colors["error"],
            font=self.fonts["body_bold"]
        ).pack(side="right", padx=5, expand=True)

    def export_truth_table_csv(self, gate_name, headers, rows):
        filepath = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")],
            title=f"Export {gate_name} Gate Truth Table"
        )
        if filepath:
            with open(filepath, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(headers)
                writer.writerows(rows)
            msg = f"Truth table exported successfully to:\n{filepath}" if self.current_lang == "EN" else f"ট্রুথ টেবিল সফলভাবে সেভ হয়েছে:\n{filepath}"
            messagebox.showinfo("Success", msg)

    def show_universal_gate_modal(self):
        gate = self.single_gate_var.get()

        modal = ctk.CTkToplevel(self.root)
        modal.title(f"Universal Gate Implementation: {gate}")
        modal.geometry("600x520")
        modal.configure(fg_color=self.colors["bg_dark"])
        modal.transient(self.root)
        modal.grab_set()

        lbl_t = f"Universal Gate Equivalents for {gate}" if self.current_lang == "EN" else f"{gate} গেটের সার্বজনীন রূপান্তর"
        ctk.CTkLabel(modal, text=lbl_t, font=self.fonts["title"], text_color=self.colors["text"]).pack(pady=(20, 10))

        equiv_info = {
            "AND": ("NAND Only:  Y = (A NAND B) NAND (A NAND B)", "NOR Only:   Y = (A NOR A) NOR (B NOR B)"),
            "OR":  ("NAND Only:  Y = (A NAND A) NAND (B NAND B)", "NOR Only:   Y = (A NOR B) NOR (A NOR B)"),
            "NOT": ("NAND Only:  Y = A NAND A",                  "NOR Only:   Y = A NOR A"),
            "NAND":("NAND Only:  Y = A NAND B (Direct)",          "NOR Only:   Y = ((A NOR A) NOR (B NOR B)) NOR ((A NOR A) NOR (B NOR B))"),
            "NOR": ("NAND Only:  Y = ((A NAND A) NAND (B NAND B)) NAND ...", "NOR Only: Y = A NOR B (Direct)"),
            "XOR": ("NAND Only:  4 NAND Gates: [A NAND B = X], [A NAND X = Y1], [B NAND X = Y2], [Y1 NAND Y2 = Out]", "NOR Only:   5 NOR Gates"),
            "XNOR":("NAND Only:  5 NAND Gates", "NOR Only:   4 NOR Gates")
        }

        nand_expr, nor_expr = equiv_info.get(gate, ("NAND Implementation", "NOR Implementation"))

        card1 = ctk.CTkFrame(modal, fg_color=self.colors["bg_card"], corner_radius=10)
        card1.pack(fill="x", padx=20, pady=10)
        lbl_nand_hdr = "⚡ Using Only NAND Gates" if self.current_lang == "EN" else "⚡ কেবল ন্যান্ড (NAND) গেট দিয়ে গঠন"
        ctk.CTkLabel(card1, text=lbl_nand_hdr, font=self.fonts["subtitle"], text_color=self.colors["accent_primary"]).pack(anchor="w", padx=15, pady=(10, 5))
        ctk.CTkLabel(card1, text=nand_expr, font=self.fonts["mono_bold"], text_color=self.colors["text"]).pack(anchor="w", padx=15, pady=(0, 10))

        card2 = ctk.CTkFrame(modal, fg_color=self.colors["bg_card"], corner_radius=10)
        card2.pack(fill="x", padx=20, pady=10)
        lbl_nor_hdr = "⚡ Using Only NOR Gates" if self.current_lang == "EN" else "⚡ কেবল নর (NOR) গেট দিয়ে গঠন"
        ctk.CTkLabel(card2, text=lbl_nor_hdr, font=self.fonts["subtitle"], text_color=self.colors["accent_secondary"]).pack(anchor="w", padx=15, pady=(10, 5))
        ctk.CTkLabel(card2, text=nor_expr, font=self.fonts["mono_bold"], text_color=self.colors["text"]).pack(anchor="w", padx=15, pady=(0, 10))

        exp_box = ctk.CTkFrame(modal, fg_color=self.colors["bg_canvas"], corner_radius=10)
        exp_box.pack(fill="both", expand=True, padx=20, pady=10)
        
        info_text = (
            "Why Universal Gates Matter in Computer Architecture:\n"
            "NAND and NOR gates are universal because ANY boolean function can be built "
            "using solely NAND or solely NOR gates. In physical microchip fabrication (CMOS), "
            "NAND gates require fewer transistors and run faster than standard AND gates!"
        ) if self.current_lang == "EN" else (
            "কেন সার্বজনীন গেট কম্পিউটার আর্কিটেকচারে গুরুত্বপূর্ণ:\n"
            "ন্যান্ড (NAND) এবং নর (NOR) গেটকে সার্বজনীন বলা হয় কারণ শুধুমাত্র ন্যান্ড বা নর গেট দিয়েই "
            "অন্য সব লজিক গেট তৈরি করা সম্ভব। মাইক্রোচিপ তৈরিতে ন্যান্ড গেটে কম ট্রানজিস্টর লাগে এবং দ্রুত কাজ করে!"
        )
        ctk.CTkLabel(exp_box, text=info_text, font=self.fonts["body"], text_color=self.colors["text_muted"], justify="left", wraplength=520).pack(padx=15, pady=15)

    # =========================================================================
    # TAB 2: COMBINATIONAL CIRCUITS & 4-BIT ALU
    # =========================================================================
    def build_tab_combinational(self):
        container = ctk.CTkFrame(self.tab_comb, fg_color="transparent")
        container.pack(fill="both", expand=True)

        left_panel = ctk.CTkScrollableFrame(container, width=320, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        left_panel.pack(side="left", fill="both", padx=(0, 12), pady=5)

        lbl_hdr = "Architecture Building Blocks" if self.current_lang == "EN" else "কম্পিউটার আর্কিটেকচার ব্লক"
        ctk.CTkLabel(left_panel, text=lbl_hdr, font=self.fonts["subtitle"], text_color=self.colors["text"]).pack(pady=(18, 12))

        circuits = ["Half Adder", "Full Adder", "4-Bit Ripple Carry Adder", "4-Bit ALU (Arithmetic Logic Unit)", "2:1 Multiplexer (MUX)", "2-to-4 Decoder", "SR Latch"]
        lbl_sel = "Select Circuit:" if self.current_lang == "EN" else "সার্কিট নির্বাচন করুন:"
        ctk.CTkLabel(left_panel, text=lbl_sel, font=self.fonts["body_bold"], text_color=self.colors["text_secondary"]).pack(anchor="w", padx=20)
        
        comb_dropdown = ctk.CTkOptionMenu(
            left_panel,
            values=circuits,
            variable=self.comb_circuit_var,
            command=self.on_comb_circuit_changed,
            width=260,
            height=36,
            corner_radius=8,
            fg_color=self.colors["bg_dark"],
            button_color=self.colors["accent_primary"],
            button_hover_color=self.colors["accent_hover"],
            text_color=self.colors["text"]
        )
        comb_dropdown.pack(pady=(6, 12), padx=20)

        # ALU Operation Selector Frame
        self.alu_op_frame = ctk.CTkFrame(left_panel, fg_color="transparent")
        lbl_alu = "ALU Control Operation:" if self.current_lang == "EN" else "এএলইউ অপারেশন:"
        ctk.CTkLabel(self.alu_op_frame, text=lbl_alu, font=self.fonts["small"], text_color=self.colors["accent_primary"]).pack(anchor="w", padx=20)
        
        alu_opt = ctk.CTkOptionMenu(
            self.alu_op_frame,
            values=["ADD", "SUB", "AND", "OR", "XOR"],
            variable=self.alu_op_var,
            command=lambda e: self.redraw_comb_circuit(),
            width=260,
            height=32,
            corner_radius=6,
            fg_color=self.colors["bg_dark"]
        )
        alu_opt.pack(pady=4, padx=20)

        self.comb_inputs_frame = ctk.CTkFrame(left_panel, fg_color="transparent")
        self.comb_inputs_frame.pack(fill="x", padx=15, pady=10)

        right_panel = ctk.CTkScrollableFrame(container, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        right_panel.pack(side="right", fill="both", expand=True, pady=5)

        viz_hdr = ctk.CTkFrame(right_panel, fg_color="transparent")
        viz_hdr.pack(fill="x", padx=22, pady=14)

        self.comb_circuit_title = ctk.CTkLabel(viz_hdr, text="Half Adder Circuit Diagram", font=self.fonts["title"], text_color=self.colors["text"])
        self.comb_circuit_title.pack(side="left")

        # Clean Spacious Canvas (Height 360px - NO squishing, NO double scrollbars!)
        self.comb_canvas = tk.Canvas(right_panel, height=360, bg=self.colors["bg_canvas"], highlightthickness=0)
        self.comb_canvas.pack(fill="x", padx=12, pady=6)
        self.comb_canvas.bind("<Configure>", lambda e: self.redraw_comb_circuit())

        # Class 6 Easy Explanation Box
        self.comb_kids_box = ctk.CTkFrame(right_panel, fg_color=self.colors["bg_dark"], corner_radius=12, border_width=1, border_color=self.colors["card_border"])
        self.comb_kids_box.pack(fill="x", padx=18, pady=(0, 8))

        lbl_easy = "💡 Easy Explanation (Class 6 Level)" if self.current_lang == "EN" else "💡 সহজ ব্যাখ্যা (ক্লাস ৬ লেভেল)"
        self.comb_kids_title = ctk.CTkLabel(self.comb_kids_box, text=lbl_easy, font=self.fonts["body_bold"], text_color=self.colors["accent_primary"])
        self.comb_kids_title.pack(anchor="w", padx=16, pady=(8, 2))

        self.comb_kids_text = ctk.CTkLabel(self.comb_kids_box, text="Analogy story text...", font=self.fonts["body"], text_color=self.colors["text"], justify="left", wraplength=700)
        self.comb_kids_text.pack(anchor="w", padx=16, pady=(0, 8))

        # Output Bar
        self.comb_output_bar = ctk.CTkFrame(right_panel, fg_color=self.colors["bg_dark"], height=52, corner_radius=12, border_width=1, border_color=self.colors["card_border"])
        self.comb_output_bar.pack(fill="x", padx=18, pady=(0, 12))

        self.comb_output_label = ctk.CTkLabel(self.comb_output_bar, text="Outputs: Sum = 0 | Carry = 0", font=self.fonts["subtitle"], text_color=self.colors["accent_primary"])
        self.comb_output_label.pack(side="left", padx=20)

        self.update_comb_inputs_ui()

    def on_comb_circuit_changed(self, choice):
        self.comb_circuit_var.set(choice)
        if choice == "4-Bit ALU (Arithmetic Logic Unit)":
            self.alu_op_frame.pack(fill="x", pady=2)
        else:
            self.alu_op_frame.pack_forget()
        self.update_comb_inputs_ui()

    def update_comb_inputs_ui(self):
        if not hasattr(self, "comb_inputs_frame") or not self.comb_inputs_frame.winfo_exists():
            return

        for widget in self.comb_inputs_frame.winfo_children():
            widget.destroy()

        circuit = self.comb_circuit_var.get()
        inputs_needed = []

        if circuit == "Half Adder":
            inputs_needed = [("Input A", "A"), ("Input B", "B")]
        elif circuit == "Full Adder":
            inputs_needed = [("Input A", "A"), ("Input B", "B"), ("Carry In (Cin)", "Cin")]
        elif circuit in ["4-Bit Ripple Carry Adder", "4-Bit ALU (Arithmetic Logic Unit)"]:
            inputs_needed = [
                ("A3 (MSB)", "A3"), ("A2", "A2"), ("A1", "A1"), ("A0 (LSB)", "A0"),
                ("B3 (MSB)", "B3"), ("B2", "B2"), ("B1", "B1"), ("B0 (LSB)", "B0")
            ]
        elif circuit == "2:1 Multiplexer (MUX)":
            inputs_needed = [("Input I0", "A"), ("Input I1", "B"), ("Select Line (S)", "Sel")]
        elif circuit == "2-to-4 Decoder":
            inputs_needed = [("Input A", "A"), ("Input B", "B"), ("Enable Line (EN)", "En")]
        elif circuit == "SR Latch":
            inputs_needed = [("Set Signal (S)", "A"), ("Reset Signal (R)", "B")]

        for label_text, var_key in inputs_needed:
            row = ctk.CTkFrame(self.comb_inputs_frame, fg_color="transparent")
            row.pack(fill="x", pady=5)
            ctk.CTkLabel(row, text=label_text, font=self.fonts["body_bold"], text_color=self.colors["text"]).pack(side="left", padx=5)
            ctk.CTkSwitch(
                row,
                text="",
                variable=self.comb_input_vars[var_key],
                command=self.redraw_comb_circuit,
                progress_color=self.colors["accent_primary"],
                width=45
            ).pack(side="right", padx=5)

        self.redraw_comb_circuit()

    def redraw_comb_circuit(self):
        if not self.comb_canvas or not self.comb_canvas.winfo_exists():
            return

        self.comb_canvas.delete("all")
        self.root.update_idletasks()
        cw = max(self.comb_canvas.winfo_width(), 900)
        ch = max(self.comb_canvas.winfo_height(), 520)

        # Update Canvas Scrollregion
        self.comb_canvas.configure(scrollregion=(0, 0, cw, ch))

        self.draw_canvas_grid(self.comb_canvas, cw, ch)

        circuit = self.comb_circuit_var.get()
        title_txt = f"{circuit} Multi-Gate Simulation" if self.current_lang == "EN" else f"{circuit} মাল্টি-গেট সিমুলেশন"
        self.comb_circuit_title.configure(text=title_txt)

        # Update Class 6 Easy Explanation Box
        lang_dict = self.COMB_EXPLANATIONS[self.current_lang]
        info = lang_dict.get(circuit, {"title": circuit, "story": ""})
        lbl_hdr = "💡 Easy Explanation:" if self.current_lang == "EN" else "💡 সহজ ব্যাখ্যা:"

        self.comb_kids_title.configure(text=f"{lbl_hdr} {info['title']}")
        self.comb_kids_text.configure(text=info['story'])

        cx, cy = cw // 2, ch // 2

        if circuit == "Half Adder":
            a = self.comb_input_vars["A"].get()
            b = self.comb_input_vars["B"].get()
            sum_val = evaluate_gate_native_direct("XOR", [a, b])
            carry_val = evaluate_gate_native_direct("AND", [a, b])

            xor_x, xor_y = cx + 50, cy - 65
            and_x, and_y = cx + 50, cy + 65

            self.draw_gate_symbol(self.comb_canvas, "XOR", xor_x, xor_y, self.colors["accent_primary"])
            self.draw_gate_symbol(self.comb_canvas, "AND", and_x, and_y, self.colors["accent_secondary"])

            in_a_x, in_a_y = cx - 220, cy - 65
            in_b_x, in_b_y = cx - 220, cy + 65

            self.draw_3d_led_node(self.comb_canvas, in_a_x, in_a_y, a, "A", is_input=True)
            self.draw_3d_led_node(self.comb_canvas, in_b_x, in_b_y, b, "B", is_input=True)

            wire_a_clr = self.colors["wire_active"] if a else self.colors["wire_inactive"]
            wire_b_clr = self.colors["wire_active"] if b else self.colors["wire_inactive"]

            # Input A Routing
            self.comb_canvas.create_line(in_a_x + 15, in_a_y, xor_x - 35, xor_y - 12, fill=wire_a_clr, width=3)
            branch_a_x = cx - 110
            self.comb_canvas.create_line(branch_a_x, in_a_y, branch_a_x, and_y - 12, fill=wire_a_clr, width=3)
            self.comb_canvas.create_line(branch_a_x, and_y - 12, and_x - 35, and_y - 12, fill=wire_a_clr, width=3)
            self.comb_canvas.create_oval(branch_a_x - 4, in_a_y - 4, branch_a_x + 4, in_a_y + 4, fill=wire_a_clr, outline="")

            # Input B Routing
            self.comb_canvas.create_line(in_b_x + 15, in_b_y, and_x - 35, and_y + 12, fill=wire_b_clr, width=3)
            branch_b_x = cx - 70
            self.comb_canvas.create_line(branch_b_x, in_b_y, branch_b_x, xor_y + 12, fill=wire_b_clr, width=3)
            self.comb_canvas.create_line(branch_b_x, xor_y + 12, xor_x - 35, xor_y + 12, fill=wire_b_clr, width=3)
            self.comb_canvas.create_oval(branch_b_x - 4, in_b_y - 4, branch_b_x + 4, in_b_y + 4, fill=wire_b_clr, outline="")

            self.draw_3d_led_node(self.comb_canvas, cx + 220, xor_y, sum_val, "Sum (S)", is_input=False)
            self.comb_canvas.create_line(xor_x + 35, xor_y, cx + 205, xor_y, fill=self.colors["wire_active"] if sum_val else self.colors["wire_inactive"], width=3)

            self.draw_3d_led_node(self.comb_canvas, cx + 220, and_y, carry_val, "Carry (C)", is_input=False)
            self.comb_canvas.create_line(and_x + 35, and_y, cx + 205, and_y, fill=self.colors["wire_active"] if carry_val else self.colors["wire_inactive"], width=3)

            self.comb_output_label.configure(text=f"Half Adder Outputs: Sum (S) = {int(sum_val)} | Carry (C) = {int(carry_val)}")

        elif circuit == "Full Adder":
            a = self.comb_input_vars["A"].get()
            b = self.comb_input_vars["B"].get()
            cin = self.comb_input_vars["Cin"].get()
            sum_val = evaluate_gate_native_direct("XOR", [a, b, cin])
            cout = evaluate_gate_native_direct("OR", [evaluate_gate_native_direct("AND", [a, b]), evaluate_gate_native_direct("AND", [cin, evaluate_gate_native_direct("XOR", [a, b])])])

            self.comb_canvas.create_rectangle(cx - 120, cy - 100, cx + 120, cy + 100, fill=self.colors["bg_card"], outline=self.colors["accent_primary"], width=4)
            self.comb_canvas.create_text(cx, cy - 65, text="FULL ADDER", fill=self.colors["text"], font=self.fonts["title"])
            self.comb_canvas.create_text(cx, cy, text="S = A ⊕ B ⊕ Cin\nCout = AB + Cin(A ⊕ B)", fill=self.colors["text_secondary"], font=self.fonts["mono_bold"], justify="center")

            self.draw_3d_led_node(self.comb_canvas, cx - 220, cy - 60, a, "A", is_input=True)
            self.comb_canvas.create_line(cx - 205, cy - 60, cx - 120, cy - 60, fill=self.colors["wire_active"] if a else self.colors["wire_inactive"], width=3)

            self.draw_3d_led_node(self.comb_canvas, cx - 220, cy, b, "B", is_input=True)
            self.comb_canvas.create_line(cx - 205, cy, cx - 120, cy, fill=self.colors["wire_active"] if b else self.colors["wire_inactive"], width=3)

            self.draw_3d_led_node(self.comb_canvas, cx - 220, cy + 60, cin, "Cin", is_input=True)
            self.comb_canvas.create_line(cx - 205, cy + 60, cx - 120, cy + 60, fill=self.colors["wire_active"] if cin else self.colors["wire_inactive"], width=3)

            self.draw_3d_led_node(self.comb_canvas, cx + 220, cy - 40, sum_val, "Sum (S)", is_input=False)
            self.comb_canvas.create_line(cx + 120, cy - 40, cx + 205, cy - 40, fill=self.colors["wire_active"] if sum_val else self.colors["wire_inactive"], width=3)

            self.draw_3d_led_node(self.comb_canvas, cx + 220, cy + 40, cout, "Cout", is_input=False)
            self.comb_canvas.create_line(cx + 120, cy + 40, cx + 205, cy + 40, fill=self.colors["wire_active"] if cout else self.colors["wire_inactive"], width=3)

            self.comb_output_label.configure(text=f"Full Adder Outputs: Sum (S) = {int(sum_val)} | Carry Out (Cout) = {int(cout)}")

        elif circuit == "4-Bit Ripple Carry Adder":
            val_a = (int(self.comb_input_vars["A3"].get()) << 3) | (int(self.comb_input_vars["A2"].get()) << 2) | (int(self.comb_input_vars["A1"].get()) << 1) | int(self.comb_input_vars["A0"].get())
            val_b = (int(self.comb_input_vars["B3"].get()) << 3) | (int(self.comb_input_vars["B2"].get()) << 2) | (int(self.comb_input_vars["B1"].get()) << 1) | int(self.comb_input_vars["B0"].get())
            total = val_a + val_b

            sum_bits = [(total >> i) & 1 for i in range(4)]
            cout = (total >> 4) & 1
            bin_str = f"0b{cout}{sum_bits[3]}{sum_bits[2]}{sum_bits[1]}{sum_bits[0]}"

            self.comb_canvas.create_text(cx, cy - 140, text=f"4-Bit Binary Addition: {val_a} + {val_b} = {total}  (Binary Result: {bin_str})", fill=self.colors["accent_primary"], font=self.fonts["subtitle"])

            for i in range(4):
                bx = cx + (1.5 - i) * 130
                self.comb_canvas.create_rectangle(bx - 45, cy - 60, bx + 45, cy + 60, fill=self.colors["bg_card"], outline=self.colors["accent_secondary"], width=3)
                self.comb_canvas.create_text(bx, cy - 30, text=f"FA {i}", fill=self.colors["text"], font=self.fonts["mono_bold"])
                self.draw_3d_led_node(self.comb_canvas, bx, cy + 20, bool(sum_bits[i]), f"S{i}", is_input=False)

            self.comb_output_label.configure(text=f"4-Bit Adder Output: Binary = {bin_str} | Decimal = {total} (Carry Out = {cout})")

        elif circuit == "4-Bit ALU (Arithmetic Logic Unit)":
            val_a = (int(self.comb_input_vars["A3"].get()) << 3) | (int(self.comb_input_vars["A2"].get()) << 2) | (int(self.comb_input_vars["A1"].get()) << 1) | int(self.comb_input_vars["A0"].get())
            val_b = (int(self.comb_input_vars["B3"].get()) << 3) | (int(self.comb_input_vars["B2"].get()) << 2) | (int(self.comb_input_vars["B1"].get()) << 1) | int(self.comb_input_vars["B0"].get())
            op = self.alu_op_var.get()

            res = 0
            c_flag = 0
            v_flag = 0

            if op == "ADD":
                res_raw = val_a + val_b
                res = res_raw & 0xF
                c_flag = 1 if res_raw > 15 else 0
                v_flag = 1 if (((val_a ^ res) & (val_b ^ res)) & 0x8) else 0
            elif op == "SUB":
                res_raw = val_a - val_b
                res = res_raw & 0xF
                c_flag = 1 if val_a >= val_b else 0
                v_flag = 1 if (((val_a ^ val_b) & (val_a ^ res)) & 0x8) else 0
            elif op == "AND":
                res = val_a & val_b
            elif op == "OR":
                res = val_a | val_b
            elif op == "XOR":
                res = val_a ^ val_b

            z_flag = 1 if res == 0 else 0
            s_flag = 1 if (res & 0x8) else 0

            res_bits = [(res >> i) & 1 for i in range(4)]
            bin_res = f"0b{res_bits[3]}{res_bits[2]}{res_bits[1]}{res_bits[0]}"
            hex_res = f"0x{res:X}"

            # Draw ALU Architecture Graphic Block
            self.comb_canvas.create_polygon(cx - 120, cy - 110, cx + 120, cy - 110, cx + 70, cy, cx + 120, cy + 110, cx - 120, cy + 110, cx - 70, cy, fill=self.colors["bg_card"], outline=self.colors["accent_primary"], width=4)
            self.comb_canvas.create_text(cx, cy - 40, text=f"ALU 4-BIT\n({op})", fill=self.colors["text"], font=self.fonts["title"], justify="center")

            # CPU Status Flags Display Box inside ALU Block
            flags_txt = f"Flags: Z={z_flag} | C={c_flag} | V={v_flag} | S={s_flag}"
            self.comb_canvas.create_text(cx, cy + 40, text=flags_txt, fill=self.colors["accent_primary"], font=self.fonts["mono_bold"])

            # Inputs A & B Buses
            self.draw_3d_led_node(self.comb_canvas, cx - 220, cy - 60, bool(val_a), f"A={val_a}", is_input=True)
            self.comb_canvas.create_line(cx - 205, cy - 60, cx - 100, cy - 60, fill=self.colors["wire_active"] if val_a else self.colors["wire_inactive"], width=4)

            self.draw_3d_led_node(self.comb_canvas, cx - 220, cy + 60, bool(val_b), f"B={val_b}", is_input=True)
            self.comb_canvas.create_line(cx - 205, cy + 60, cx - 100, cy + 60, fill=self.colors["wire_active"] if val_b else self.colors["wire_inactive"], width=4)

            # Output Y Bus
            self.draw_3d_led_node(self.comb_canvas, cx + 220, cy, bool(res), f"Y={res}", is_input=False)
            self.comb_canvas.create_line(cx + 100, cy, cx + 205, cy, fill=self.colors["wire_active"] if res else self.colors["wire_inactive"], width=4)

            self.comb_output_label.configure(text=f"ALU Output: Binary = {bin_res} | Hex = {hex_res} | Decimal = {res} | CPU Flags: Z={z_flag}, C={c_flag}, V={v_flag}, S={s_flag}")

        elif circuit == "2:1 Multiplexer (MUX)":
            i0 = self.comb_input_vars["A"].get()
            i1 = self.comb_input_vars["B"].get()
            s = self.comb_input_vars["Sel"].get()
            y = i1 if s else i0

            self.comb_canvas.create_polygon(cx - 80, cy - 110, cx + 80, cy - 60, cx + 80, cy + 60, cx - 80, cy + 110, fill=self.colors["bg_card"], outline=self.colors["accent_primary"], width=4)
            self.comb_canvas.create_text(cx, cy, text=f"2:1 MUX\n\nPassing: {'Input I1' if s else 'Input I0'}", fill=self.colors["text"], font=self.fonts["subtitle"], justify="center")

            self.draw_3d_led_node(self.comb_canvas, cx - 200, cy - 50, i0, "I0", is_input=True)
            self.comb_canvas.create_line(cx - 185, cy - 50, cx - 80, cy - 50, fill=self.colors["wire_active"] if i0 else self.colors["wire_inactive"], width=3)

            self.draw_3d_led_node(self.comb_canvas, cx - 200, cy + 50, i1, "I1", is_input=True)
            self.comb_canvas.create_line(cx - 185, cy + 50, cx - 80, cy + 50, fill=self.colors["wire_active"] if i1 else self.colors["wire_inactive"], width=3)

            self.draw_3d_led_node(self.comb_canvas, cx, cy + 160, s, "Sel", is_input=True)
            self.comb_canvas.create_line(cx, cy + 145, cx, cy + 85, fill=self.colors["wire_active"] if s else self.colors["wire_inactive"], width=3)

            self.draw_3d_led_node(self.comb_canvas, cx + 200, cy, y, "Y", is_input=False)
            self.comb_canvas.create_line(cx + 80, cy, cx + 185, cy, fill=self.colors["wire_active"] if y else self.colors["wire_inactive"], width=3)

            self.comb_output_label.configure(text=f"MUX Output Y = {int(y)}  (Passing {'Input I1' if s else 'Input I0'})")

        elif circuit == "2-to-4 Decoder":
            a = self.comb_input_vars["A"].get()
            b = self.comb_input_vars["B"].get()
            en = self.comb_input_vars["En"].get()

            idx = (int(a) << 1) | int(b)
            outputs = [0, 0, 0, 0]
            if en:
                outputs[idx] = 1

            self.comb_canvas.create_rectangle(cx - 100, cy - 120, cx + 100, cy + 120, fill=self.colors["bg_card"], outline=self.colors["accent_primary"], width=4)
            self.comb_canvas.create_text(cx, cy - 90, text="2-to-4 DECODER", fill=self.colors["text"], font=self.fonts["subtitle"])

            self.draw_3d_led_node(self.comb_canvas, cx - 220, cy - 40, a, "A", is_input=True)
            self.comb_canvas.create_line(cx - 205, cy - 40, cx - 100, cy - 40, fill=self.colors["wire_active"] if a else self.colors["wire_inactive"], width=3)

            self.draw_3d_led_node(self.comb_canvas, cx - 220, cy + 40, b, "B", is_input=True)
            self.comb_canvas.create_line(cx - 205, cy + 40, cx - 100, cy + 40, fill=self.colors["wire_active"] if b else self.colors["wire_inactive"], width=3)

            for i in range(4):
                y_pos = cy - 75 + i * 50
                self.draw_3d_led_node(self.comb_canvas, cx + 220, y_pos, bool(outputs[i]), f"Y{i}", is_input=False)
                self.comb_canvas.create_line(cx + 100, y_pos, cx + 205, y_pos, fill=self.colors["wire_active"] if outputs[i] else self.colors["wire_inactive"], width=3)

            self.comb_output_label.configure(text=f"Active Decoder Line: Y{idx} = {outputs[idx]}" if en else "Decoder Disabled (EN=0)")

        elif circuit == "SR Latch":
            s = self.comb_input_vars["A"].get()
            r = self.comb_input_vars["B"].get()

            if s and r:
                q_text = "INVALID (1, 1)"
                q_val = False
            elif s:
                q_text = "SET (Q = 1)"
                q_val = True
            elif r:
                q_text = "RESET (Q = 0)"
                q_val = False
            else:
                q_text = "HOLD (Memory)"
                q_val = False

            self.comb_canvas.create_rectangle(cx - 100, cy - 90, cx + 100, cy + 90, fill=self.colors["bg_card"], outline=self.colors["accent_secondary"], width=4)
            self.comb_canvas.create_text(cx, cy, text=f"SR LATCH\n\nState: {q_text}", fill=self.colors["text"], font=self.fonts["subtitle"], justify="center")

            self.draw_3d_led_node(self.comb_canvas, cx - 220, cy - 40, s, "S", is_input=True)
            self.comb_canvas.create_line(cx - 205, cy - 40, cx - 100, cy - 40, fill=self.colors["wire_active"] if s else self.colors["wire_inactive"], width=3)

            self.draw_3d_led_node(self.comb_canvas, cx - 220, cy + 40, r, "R", is_input=True)
            self.comb_canvas.create_line(cx - 205, cy + 40, cx - 100, cy + 40, fill=self.colors["wire_active"] if r else self.colors["wire_inactive"], width=3)

            self.draw_3d_led_node(self.comb_canvas, cx + 220, cy - 40, q_val, "Q", is_input=False)
            self.comb_canvas.create_line(cx + 100, cy - 40, cx + 205, cy - 40, fill=self.colors["wire_active"] if q_val else self.colors["wire_inactive"], width=3)

            self.draw_3d_led_node(self.comb_canvas, cx + 220, cy + 40, not q_val if not (s and r) else False, "Q'", is_input=False)
            self.comb_canvas.create_line(cx + 100, cy + 40, cx + 205, cy + 40, fill=self.colors["wire_active"] if not q_val else self.colors["wire_inactive"], width=3)

            self.comb_output_label.configure(text=f"SR Latch State: {q_text}")

    # =========================================================================
    # TAB 3: CUSTOM EXPRESSION BUILDER & KARNAUGH MAP (K-MAP) SOLVER
    # =========================================================================
    def build_tab_kmap(self):
        container = ctk.CTkFrame(self.tab_kmap, fg_color="transparent")
        container.pack(fill="both", expand=True)

        entry_frame = ctk.CTkFrame(container, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        entry_frame.pack(fill="x", pady=(0, 12))

        lbl_expr_title = "Custom Boolean Expression Input:" if self.current_lang == "EN" else "কাস্টম বুলিয়ান এক্সপ্রেশন ইনপুট:"
        ctk.CTkLabel(entry_frame, text=lbl_expr_title, font=self.fonts["subtitle"], text_color=self.colors["text"]).pack(anchor="w", padx=20, pady=(12, 2))

        lbl_expr_sub = "Supports 1-4 variables (A, B, C, D) & operators: AND (&, *), OR (|, +), NOT (!, ~), XOR (^). Example: (A & B) | (!C & D)" if self.current_lang == "EN" else "১-৪টি ভেরিয়েবল (A, B, C, D) এবং অপারেটর সাপোর্ট করে: AND (&, *), OR (|, +), NOT (!, ~), XOR (^)। উদাহরণ: (A & B) | (!C & D)"
        ctk.CTkLabel(entry_frame, text=lbl_expr_sub, font=self.fonts["small"], text_color=self.colors["text_muted"]).pack(anchor="w", padx=20, pady=(0, 5))

        input_row = ctk.CTkFrame(entry_frame, fg_color="transparent")
        input_row.pack(fill="x", padx=20, pady=(0, 16))

        self.expr_entry = ctk.CTkEntry(
            input_row,
            placeholder_text="e.g. (A & B) | !C",
            font=self.fonts["mono_bold"],
            height=38,
            width=500
        )
        self.expr_entry.insert(0, "(A & B) | !C")
        self.expr_entry.pack(side="left", fill="x", expand=True, padx=(0, 12))

        btn_solve = "🧮 Solve & Generate K-Map" if self.current_lang == "EN" else "🧮 কে-ম্যাপ তৈরি করুন"
        ctk.CTkButton(
            input_row,
            text=btn_solve,
            command=self.solve_custom_expression,
            fg_color=self.colors["accent_primary"],
            text_color="#000000" if self.colors["mode"] == "light" else "#0F0B1E",
            font=self.fonts["body_bold"],
            height=38,
            width=220
        ).pack(side="right")

        split_frame = ctk.CTkFrame(container, fg_color="transparent")
        split_frame.pack(fill="both", expand=True)

        left_box = ctk.CTkFrame(split_frame, width=340, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        left_box.pack(side="left", fill="both", padx=(0, 12))

        lbl_tt_hdr = "Expression Truth Table" if self.current_lang == "EN" else "এক্সপ্রেশনের ট্রুথ টেবিল"
        ctk.CTkLabel(left_box, text=lbl_tt_hdr, font=self.fonts["subtitle"], text_color=self.colors["text"]).pack(pady=12)

        self.kmap_tt_frame = ctk.CTkScrollableFrame(left_box, fg_color=self.colors["bg_canvas"], corner_radius=10)
        self.kmap_tt_frame.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        right_box = ctk.CTkScrollableFrame(split_frame, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        right_box.pack(side="right", fill="both", expand=True)

        lbl_kmap_hdr = "Karnaugh Map (K-Map) & Simplification" if self.current_lang == "EN" else "কার্নফ ম্যাপ (K-Map) ও সরলীকরণ"
        ctk.CTkLabel(right_box, text=lbl_kmap_hdr, font=self.fonts["subtitle"], text_color=self.colors["text"]).pack(pady=12)

        self.kmap_sop_label = ctk.CTkLabel(
            right_box,
            text="Simplified Expression: Y = ...",
            font=self.fonts["mono_bold"],
            text_color=self.colors["accent_primary"]
        )
        self.kmap_sop_label.pack(pady=(0, 10))

        # Clean Spacious Canvas (Height 340px - NO squishing, NO double scrollbars!)
        self.kmap_grid_canvas = tk.Canvas(right_box, height=340, bg=self.colors["bg_canvas"], highlightthickness=0)
        self.kmap_grid_canvas.pack(fill="x", padx=12, pady=6)
        self.kmap_grid_canvas.bind("<Configure>", lambda e: self.solve_custom_expression())

        # Step-by-Step Result Calculation Breakdown Card (Packed below canvas inside unified scrollable frame)
        self.kmap_calc_box = ctk.CTkFrame(right_box, fg_color=self.colors["bg_dark"], corner_radius=10, border_width=1, border_color=self.colors["card_border"])
        self.kmap_calc_box.pack(fill="x", padx=12, pady=10)

        self.solve_custom_expression()

    def solve_custom_expression(self):
        if not hasattr(self, "expr_entry") or not self.expr_entry.winfo_exists():
            return

        expr_str = self.expr_entry.get().strip()
        if not expr_str:
            return

        vars_found = sorted(list(set(re.findall(r'\b[A-Za-z]\b', expr_str))))
        if not vars_found or len(vars_found) > 4:
            err_msg = "Please use between 1 and 4 variable names (e.g. A, B, C, D)." if self.current_lang == "EN" else "অনুগ্রহ করে ১ থেকে ৪টি ভেরিয়েবল ব্যবহার করুন (যেমন A, B, C, D)।"
            messagebox.showerror("Error", err_msg)
            return

        py_expr = expr_str.replace("&", " and ").replace("|", " or ").replace("!", " not ").replace("~", " not ").replace("^", " != ").replace("*", " and ").replace("+", " or ")

        for widget in self.kmap_tt_frame.winfo_children():
            widget.destroy()

        hdr_frame = ctk.CTkFrame(self.kmap_tt_frame, fg_color=self.colors["accent_primary"], corner_radius=6)
        hdr_frame.pack(fill="x", pady=3)

        out_lbl = "Output Y" if self.current_lang == "EN" else "আউটপুট Y"
        for v in vars_found + [out_lbl]:
            ctk.CTkLabel(hdr_frame, text=v, font=self.fonts["body_bold"], text_color="#000000" if self.colors["mode"] == "light" else "#0F0B1E").pack(side="left", expand=True, pady=4)

        minterms = []
        num_v = len(vars_found)

        for i in range(2 ** num_v):
            vals = [(i >> (num_v - 1 - j)) & 1 for j in range(num_v)]
            env = {v: bool(vals[idx]) for idx, v in enumerate(vars_found)}
            try:
                out_bool = bool(eval(py_expr, {}, env))
            except Exception:
                out_bool = False

            if out_bool:
                minterms.append(i)

            row_f = ctk.CTkFrame(self.kmap_tt_frame, fg_color=self.colors["bg_dark"] if i % 2 == 0 else self.colors["bg_card"])
            row_f.pack(fill="x", pady=1)

            for idx, c in enumerate(vals + [int(out_bool)]):
                is_out = (idx == len(vals))
                cell_str = str(c)
                clr = (self.colors["success"] if c == 1 else self.colors["warning"]) if is_out else self.colors["text"]
                ctk.CTkLabel(row_f, text=cell_str, font=self.fonts["mono_bold"], text_color=clr).pack(side="left", expand=True, pady=3)

        self.draw_kmap_grid(vars_found, minterms)

    def draw_kmap_grid(self, vars_found, minterms):
        if not self.kmap_grid_canvas or not self.kmap_grid_canvas.winfo_exists():
            return

        self.kmap_grid_canvas.delete("all")
        self.root.update_idletasks()
        cw = max(self.kmap_grid_canvas.winfo_width(), 700)
        num_v = len(vars_found)
        required_h = 320 if num_v <= 3 else 400
        ch = max(self.kmap_grid_canvas.winfo_height(), required_h)

        # Update Canvas Scrollregion
        self.kmap_grid_canvas.configure(scrollregion=(0, 0, cw, required_h))
        self.draw_canvas_grid(self.kmap_grid_canvas, cw, ch)
        cx, cy = cw // 2, required_h // 2 + 15

        num_v = len(vars_found)

        # Execute Quine-McCluskey Academic Engine
        final_expr, group_details, calc_steps = solve_quine_mccluskey_academic(num_v, minterms, vars_found)

        # Update Header Title & Calculation Panel
        self.kmap_sop_label.configure(text=f"Simplified Result: {final_expr}")

        if hasattr(self, "kmap_calc_box") and self.kmap_calc_box.winfo_exists():
            for widget in self.kmap_calc_box.winfo_children():
                widget.destroy()

            lbl_step_hdr = "📊 Step-by-Step Result & Simplification Calculations:" if self.current_lang == "EN" else "📊 পর্যায়ক্রমিক ফলাফল ও সরলীকরণ গণনা:"
            ctk.CTkLabel(self.kmap_calc_box, text=lbl_step_hdr, font=self.fonts["subtitle"], text_color=self.colors["accent_primary"]).pack(anchor="w", padx=10, pady=(4, 2))

            for step in calc_steps:
                ctk.CTkLabel(self.kmap_calc_box, text=step, font=self.fonts["mono_bold"], text_color=self.colors["text"], justify="left").pack(anchor="w", padx=10, pady=2)

        # Gray Code Mapping for Coordinates
        m_pos = {}
        if num_v == 2:
            cell_w, cell_h = 90, 90
            ox, oy = cx - cell_w, cy - cell_h // 2
            row_labels = ["A=0", "A=1"]
            col_labels = ["B=0", "B=1"]
            grid_matrix = [[0, 1], [2, 3]]
            header_txt = f"{vars_found[0]} \\ {vars_found[1]}"
        elif num_v == 3:
            cell_w, cell_h = 100, 80
            ox, oy = cx - 2 * cell_w, cy - cell_h
            row_labels = ["0", "1"]
            col_labels = ["00", "01", "11", "10"]
            grid_matrix = [[0, 1, 3, 2], [4, 5, 7, 6]]
            header_txt = f"{vars_found[0]} \\ {vars_found[1]}{vars_found[2]}"
        else: # 4 vars
            cell_w, cell_h = 80, 65
            ox, oy = cx - 2 * cell_w, cy - 2 * cell_h
            row_labels = ["00", "01", "11", "10"]
            col_labels = ["00", "01", "11", "10"]
            grid_matrix = [
                [0, 1, 3, 2],
                [4, 5, 7, 6],
                [12, 13, 15, 14],
                [8, 9, 11, 10]
            ]
            header_txt = f"{vars_found[0]}{vars_found[1]} \\ {vars_found[2]}{vars_found[3]}"

        for r in range(len(grid_matrix)):
            for c in range(len(grid_matrix[r])):
                m_pos[grid_matrix[r][c]] = (r, c)

        # Draw Grid Header Labels
        self.kmap_grid_canvas.create_text(ox - 40, oy - 25, text=header_txt, fill=self.colors["text"], font=self.fonts["title"])

        for c_idx, c_label in enumerate(col_labels):
            self.kmap_grid_canvas.create_text(ox + c_idx * cell_w + cell_w // 2, oy - 18, text=c_label, fill=self.colors["accent_primary"], font=self.fonts["mono_bold"])

        for r_idx, r_label in enumerate(row_labels):
            self.kmap_grid_canvas.create_text(ox - 30, oy + r_idx * cell_h + cell_h // 2, text=r_label, fill=self.colors["accent_primary"], font=self.fonts["mono_bold"])

        # Map Cells to Group Colors
        cell_colors = {}
        for g in group_details:
            for m in g["minterms"]:
                cell_colors[m] = g["color"]

        # Draw Grid Cells
        for r_idx in range(len(grid_matrix)):
            for c_idx in range(len(grid_matrix[r_idx])):
                m_val = grid_matrix[r_idx][c_idx]
                x = ox + c_idx * cell_w
                y = oy + r_idx * cell_h
                is_active = m_val in minterms

                bg_clr = cell_colors.get(m_val, self.colors["accent_primary"]) if is_active else self.colors["bg_card"]
                text_clr = "#000000" if is_active else self.colors["text"]

                self.kmap_grid_canvas.create_rectangle(x, y, x + cell_w, y + cell_h, fill=bg_clr, outline=self.colors["wire_inactive"], width=2)
                self.kmap_grid_canvas.create_text(x + cell_w // 2, y + cell_h // 2, text="1" if is_active else "0", fill=text_clr, font=("Consolas", 20, "bold"))
                self.kmap_grid_canvas.create_text(x + 15, y + 15, text=f"m{m_val}", fill=self.colors["text_muted"], font=self.fonts["small"])

        # Draw Grouping Loops (Rounded ovals & rectangles around prime implicant groups)
        for g in group_details:
            clr = g["color"]
            m_list = g["minterms"]

            coords = [m_pos[m] for m in m_list if m in m_pos]
            if not coords:
                continue

            r_indices = [r for r, c in coords]
            c_indices = [c for r, c in coords]

            min_r, max_r = min(r_indices), max(r_indices)
            min_c, max_c = min(c_indices), max(c_indices)

            is_contiguous_c = (max_c - min_c + 1) == len(set(c_indices))
            is_contiguous_r = (max_r - min_r + 1) == len(set(r_indices))

            if is_contiguous_c and is_contiguous_r:
                gx1 = ox + min_c * cell_w + 6
                gy1 = oy + min_r * cell_h + 6
                gx2 = ox + (max_c + 1) * cell_w - 6
                gy2 = oy + (max_r + 1) * cell_h - 6

                # Draw Thick Glowing Group Loop Border
                self.kmap_grid_canvas.create_rectangle(gx1, gy1, gx2, gy2, outline=clr, width=4)

    # =========================================================================
    # TAB 4: 7400 IC CHIP VISUALIZER
    # =========================================================================
    def build_tab_ic_chips(self):
        container = ctk.CTkFrame(self.tab_ic, fg_color="transparent")
        container.pack(fill="both", expand=True)

        left_box = ctk.CTkScrollableFrame(container, width=330, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        left_box.pack(side="left", fill="both", padx=(0, 12), pady=5)

        lbl_hdr = "7400 Series IC Selector" if self.current_lang == "EN" else "৭৪০০ সিরিজ আইসি সিলেকশন"
        ctk.CTkLabel(left_box, text=lbl_hdr, font=self.fonts["subtitle"], text_color=self.colors["text"]).pack(pady=(14, 6))

        self.selected_ic_key = tk.StringVar(value="7400")
        
        ic_dropdown = ctk.CTkOptionMenu(
            left_box,
            values=[f"{k}: {v['name']}" for k, v in self.IC_CHIPS.items()],
            command=self.on_ic_chip_changed,
            width=280,
            height=34,
            corner_radius=8,
            fg_color=self.colors["bg_dark"],
            button_color=self.colors["accent_primary"],
            button_hover_color=self.colors["accent_hover"],
            text_color=self.colors["text"]
        )
        ic_dropdown.pack(pady=4, padx=15)

        # Interactive All 4 Internal Gate Switches Frame
        test_frame = ctk.CTkScrollableFrame(left_box, fg_color=self.colors["bg_dark"], corner_radius=10, border_width=1, border_color=self.colors["card_border"], height=280)
        test_frame.pack(fill="x", padx=15, pady=8)

        lbl_test_hdr = "⚡ All 4 Gates Pin Tester" if self.current_lang == "EN" else "⚡ ৪টি গেটের পিন টেস্টার"
        ctk.CTkLabel(test_frame, text=lbl_test_hdr, font=self.fonts["body_bold"], text_color=self.colors["accent_primary"]).pack(anchor="w", padx=10, pady=(6, 4))

        gate_configs = [
            ("Gate 1 (Pins 1, 2)", "G1_A", "G1_B", "Pin 1 (1A)", "Pin 2 (1B)"),
            ("Gate 2 (Pins 4, 5)", "G2_A", "G2_B", "Pin 4 (2A)", "Pin 5 (2B)"),
            ("Gate 3 (Pins 9, 10)", "G3_A", "G3_B", "Pin 9 (3A)", "Pin 10 (3B)"),
            ("Gate 4 (Pins 12, 13)", "G4_A", "G4_B", "Pin 12 (4A)", "Pin 13 (4B)")
        ]

        for g_lbl, key_a, key_b, pin_a_txt, pin_b_txt in gate_configs:
            g_box = ctk.CTkFrame(test_frame, fg_color=self.colors["bg_card"], corner_radius=8)
            g_box.pack(fill="x", pady=4, padx=4)
            ctk.CTkLabel(g_box, text=g_lbl, font=self.fonts["small"], text_color=self.colors["accent_secondary"]).pack(anchor="w", padx=8, pady=(4, 2))

            r1 = ctk.CTkFrame(g_box, fg_color="transparent")
            r1.pack(fill="x", padx=8, pady=1)
            ctk.CTkLabel(r1, text=pin_a_txt, font=self.fonts["small"], text_color=self.colors["text"]).pack(side="left")
            ctk.CTkSwitch(r1, text="", variable=self.ic_switches[key_a], command=self.redraw_ic_chip_pinout, width=38, progress_color=self.colors["accent_primary"]).pack(side="right")

            r2 = ctk.CTkFrame(g_box, fg_color="transparent")
            r2.pack(fill="x", padx=8, pady=(1, 4))
            ctk.CTkLabel(r2, text=pin_b_txt, font=self.fonts["small"], text_color=self.colors["text"]).pack(side="left")
            ctk.CTkSwitch(r2, text="", variable=self.ic_switches[key_b], command=self.redraw_ic_chip_pinout, width=38, progress_color=self.colors["accent_primary"]).pack(side="right")

        right_box = ctk.CTkFrame(container, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        right_box.pack(side="right", fill="both", expand=True, pady=5)

        self.ic_chip_title = ctk.CTkLabel(right_box, text="7400 Quad 2-Input NAND Gate IC Pinout & Internal Logic", font=self.fonts["title"], text_color=self.colors["text"])
        self.ic_chip_title.pack(pady=12)

        # Dual Scrollbar Wrapper
        self.ic_canvas = self.create_scrollable_canvas(right_box)
        self.ic_canvas.bind("<Configure>", lambda e: self.redraw_ic_chip_pinout())

        self.redraw_ic_chip_pinout()

    def on_ic_chip_changed(self, choice):
        key = choice.split(":")[0]
        self.selected_ic_key.set(key)
        self.redraw_ic_chip_pinout()

    def redraw_ic_chip_pinout(self):
        """Clean 7400 DIP-14 Breadboard Visualizer with ZERO Text Overlaps & Crisp Labels"""
        if not self.ic_canvas or not self.ic_canvas.winfo_exists():
            return

        self.ic_canvas.delete("all")
        self.root.update_idletasks()
        cw = max(self.ic_canvas.winfo_width(), 900)
        ch = max(self.ic_canvas.winfo_height(), 560)

        # Update Canvas Scrollregion
        self.ic_canvas.configure(scrollregion=(0, 0, cw, ch))

        self.draw_canvas_grid(self.ic_canvas, cw, ch)

        key = self.selected_ic_key.get()
        chip_info = self.IC_CHIPS.get(key, self.IC_CHIPS["7400"])
        gate_type = chip_info["type"]

        hdr_txt = f"{chip_info['name']} Internal Schematic & Pinout" if self.current_lang == "EN" else f"{chip_info['name']} অভ্যন্তরীণ সার্কিট ও পিনআউট"
        self.ic_chip_title.configure(text=hdr_txt)
        cx, cy = cw // 2, ch // 2

        # 3D Microchip Body Dimensions (Widen body to 420px to eliminate text overlaps!)
        ic_w, ic_h = 420, 440
        ic_left = cx - ic_w // 2
        ic_right = cx + ic_w // 2
        ic_top = cy - ic_h // 2
        ic_bottom = cy + ic_h // 2

        # 3D Drop Shadow Box
        self.ic_canvas.create_rectangle(ic_left + 8, ic_top + 8, ic_right + 8, ic_bottom + 8, fill="#040308", outline="")
        
        # IC Casing Body
        self.ic_canvas.create_rectangle(ic_left, ic_top, ic_right, ic_bottom, fill="#121212", outline=self.colors["accent_primary"], width=3)
        
        # Top 3D Notch Arc
        self.ic_canvas.create_arc(cx - 30, ic_top - 30, cx + 30, ic_top + 30, start=180, extent=180, fill=self.colors["bg_canvas"], outline=self.colors["accent_primary"], width=3)
        # Pin 1 Dot Stamp
        self.ic_canvas.create_oval(ic_left + 15, ic_top + 15, ic_left + 25, ic_top + 25, fill="#FFFFFF", outline="")

        # Laser Inscribed Chip Stamp
        self.ic_canvas.create_text(cx, ic_top + 30, text=f"{chip_info['part']}  |  TEXAS INSTRUMENTS", fill="#F3F4F6", font=("Consolas", 12, "bold"))

        # Power Rail Text outside gate area
        self.ic_canvas.create_text(cx, ic_top + 52, text="⚡ +5.0V VCC POWER RAIL ⚡", fill=self.colors["success"], font=self.fonts["small"])
        self.ic_canvas.create_text(cx, ic_bottom - 20, text="⏚ 0.0V GND GROUND RAIL ⏚", fill=self.colors["error"], font=self.fonts["small"])

        # Evaluate Live Signals for ALL 4 Gates
        g1_out = evaluate_gate_native_direct(gate_type, [self.ic_switches["G1_A"].get(), self.ic_switches["G1_B"].get()])
        g2_out = evaluate_gate_native_direct(gate_type, [self.ic_switches["G2_A"].get(), self.ic_switches["G2_B"].get()])
        g3_out = evaluate_gate_native_direct(gate_type, [self.ic_switches["G3_A"].get(), self.ic_switches["G3_B"].get()])
        g4_out = evaluate_gate_native_direct(gate_type, [self.ic_switches["G4_A"].get(), self.ic_switches["G4_B"].get()])

        pin_states_left = [
            self.ic_switches["G1_A"].get(), self.ic_switches["G1_B"].get(), g1_out,
            self.ic_switches["G2_A"].get(), self.ic_switches["G2_B"].get(), g2_out, False
        ]
        pin_states_right = [
            True, self.ic_switches["G4_B"].get(), self.ic_switches["G4_A"].get(), g4_out,
            self.ic_switches["G3_B"].get(), self.ic_switches["G3_A"].get(), g3_out
        ]

        pin_labels_left = ["1A", "1B", "1Y", "2A", "2B", "2Y", "GND (0V)"]
        pin_labels_right = ["VCC (5V)", "4B", "4A", "4Y", "3B", "3A", "3Y"]

        for i in range(7):
            y_pin = ic_top + 85 + i * 48
            
            # --- LEFT PINS (Pins 1 to 7) ---
            pin_num_l = i + 1
            st_l = pin_states_left[i]
            pin_clr_l = self.colors["error"] if pin_num_l == 7 else (self.colors["success"] if st_l else self.colors["warning"])

            self.ic_canvas.create_rectangle(ic_left - 45, y_pin - 10, ic_left, y_pin + 10, fill="#A0A0A0", outline="#E0E0E0", width=2)
            self.ic_canvas.create_oval(ic_left - 20, y_pin - 4, ic_left - 12, y_pin + 4, fill=pin_clr_l, outline="")
            self.ic_canvas.create_text(ic_left - 60, y_pin, text=str(pin_num_l), fill=pin_clr_l, font=self.fonts["mono_bold"])
            self.ic_canvas.create_text(ic_left + 35, y_pin, text=f"{pin_labels_left[i]} ({int(st_l)})", fill=self.colors["text"], font=self.fonts["mono_bold"])

            # --- RIGHT PINS (Pins 14 to 8) ---
            pin_num_r = 14 - i
            st_r = pin_states_right[i]
            pin_clr_r = self.colors["success"] if pin_num_r == 14 else (self.colors["success"] if st_r else self.colors["warning"])

            self.ic_canvas.create_rectangle(ic_right, y_pin - 10, ic_right + 45, y_pin + 10, fill="#A0A0A0", outline="#E0E0E0", width=2)
            self.ic_canvas.create_oval(ic_right + 12, y_pin - 4, ic_right + 20, y_pin + 4, fill=pin_clr_r, outline="")
            self.ic_canvas.create_text(ic_right + 60, y_pin, text=str(pin_num_r), fill=pin_clr_r, font=self.fonts["mono_bold"])
            self.ic_canvas.create_text(ic_right - 35, y_pin, text=f"{pin_labels_right[i]} ({int(st_r)})", fill=self.colors["text"], font=self.fonts["mono_bold"])

        # --- DRAW INTERNAL IEEE LOGIC GATES IN 4 QUADRANTS ---
        g1_x, g1_y = cx - 110, ic_top + 130
        self.draw_gate_symbol(self.ic_canvas, gate_type, g1_x, g1_y, self.colors["success"] if g1_out else self.colors["accent_primary"])
        self.ic_canvas.create_text(g1_x, g1_y - 30, text=f"GATE 1 (Y={int(g1_out)})", fill=self.colors["text_secondary"], font=self.fonts["mono_bold"])

        g2_x, g2_y = cx - 110, ic_top + 270
        self.draw_gate_symbol(self.ic_canvas, gate_type, g2_x, g2_y, self.colors["success"] if g2_out else self.colors["accent_primary"])
        self.ic_canvas.create_text(g2_x, g2_y - 30, text=f"GATE 2 (Y={int(g2_out)})", fill=self.colors["text_secondary"], font=self.fonts["mono_bold"])

        g3_x, g3_y = cx + 110, ic_top + 270
        self.draw_gate_symbol(self.ic_canvas, gate_type, g3_x, g3_y, self.colors["success"] if g3_out else self.colors["accent_primary"])
        self.ic_canvas.create_text(g3_x, g3_y - 30, text=f"GATE 3 (Y={int(g3_out)})", fill=self.colors["text_secondary"], font=self.fonts["mono_bold"])

        g4_x, g4_y = cx + 110, ic_top + 130
        self.draw_gate_symbol(self.ic_canvas, gate_type, g4_x, g4_y, self.colors["success"] if g4_out else self.colors["accent_primary"])
        self.ic_canvas.create_text(g4_x, g4_y - 30, text=f"GATE 4 (Y={int(g4_out)})", fill=self.colors["text_secondary"], font=self.fonts["mono_bold"])

        # Internal Copper Rails (VCC Pin 14 & GND Pin 7)
        self.ic_canvas.create_line(ic_right, ic_top + 85, cx, ic_top + 85, fill=self.colors["success"], width=3, dash=(4, 2))
        self.ic_canvas.create_line(ic_left, ic_top + 373, cx, ic_top + 373, fill=self.colors["error"], width=3, dash=(4, 2))

    # =========================================================================
    # TAB 5: OSCILLOSCOPE WITH CLEAN SIGNAL LABELS (+5V (1), 0V (0), ↑ 1, ↓ 0)
    # =========================================================================
    def build_tab_timing(self):
        container = ctk.CTkFrame(self.tab_timing, fg_color="transparent")
        container.pack(fill="both", expand=True)

        hdr = ctk.CTkFrame(container, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        hdr.pack(fill="x", pady=(0, 10))

        lbl_hdr = "Digital Logic Course Oscilloscope & Analyzer" if self.current_lang == "EN" else "ডিজিটাল লজিক অসিলোস্কোপ ও সিগন্যাল অ্যানালাইজার"
        ctk.CTkLabel(hdr, text=lbl_hdr, font=self.fonts["title"], text_color=self.colors["text"]).pack(side="left", padx=18, pady=10)

        # Target Circuit Source Selector Dropdown
        sources = [
            "Single Gate: AND", "Single Gate: OR", "Single Gate: NAND", "Single Gate: NOR", "Single Gate: XOR", "Single Gate: XNOR",
            "Combinational: Half Adder (S, C)", "Combinational: Full Adder (S, Cout)",
            "Sequential: D Flip-Flop (CLK, D, Q)", "Sequential: 4-Bit Binary Counter"
        ]
        
        ctk.CTkLabel(hdr, text="Target Source:", font=self.fonts["small"], text_color=self.colors["text_muted"]).pack(side="left", padx=(10, 2))
        self.timing_source_dropdown = ctk.CTkOptionMenu(
            hdr,
            values=sources,
            variable=self.timing_target_var,
            command=lambda e: self.clear_timing_history(),
            width=210,
            height=30,
            corner_radius=6,
            fg_color=self.colors["bg_dark"],
            text_color=self.colors["text"]
        )
        self.timing_source_dropdown.pack(side="left", padx=4)

        # Custom Parameter Calculator Modal Launcher Button
        lbl_cust_calc = "🧮 Custom Calculation" if self.current_lang == "EN" else "🧮 কাস্টম হিসাব"
        ctk.CTkButton(
            hdr,
            text=lbl_cust_calc,
            command=self.show_custom_calculation_modal,
            fg_color=self.colors["accent_tertiary"],
            text_color="#000000" if self.colors["mode"] == "light" else "#0B0717",
            font=self.fonts["body_bold"],
            corner_radius=8,
            width=140
        ).pack(side="left", padx=8)

        # Controls: Frequency & Pulse buttons
        freq_box = ctk.CTkFrame(hdr, fg_color="transparent")
        freq_box.pack(side="right", padx=10)

        ctk.CTkLabel(freq_box, text="⚡ Frequency (f):", font=self.fonts["small"], text_color=self.colors["text_muted"]).pack(side="left", padx=2)
        freq_dropdown = ctk.CTkOptionMenu(
            freq_box,
            values=["1 Hz", "2 Hz", "5 Hz", "10 Hz", "50 Hz", "100 Hz"],
            command=self.on_freq_changed,
            width=85,
            height=30,
            corner_radius=6,
            fg_color=self.colors["bg_dark"],
            text_color=self.colors["text"]
        )
        freq_dropdown.set("1 Hz")
        freq_dropdown.pack(side="left", padx=4)

        lbl_auto = "▶️ Auto Pulse" if self.current_lang == "EN" else "▶️ অটো পালস"
        self.auto_clock_btn = ctk.CTkButton(
            hdr,
            text=lbl_auto,
            command=self.toggle_auto_clock,
            fg_color=self.colors["accent_secondary"],
            font=self.fonts["body_bold"],
            corner_radius=8,
            width=100
        )
        self.auto_clock_btn.pack(side="right", padx=4)

        lbl_step = "⚡ Step CLK Pulse" if self.current_lang == "EN" else "⚡ স্টেপ সিএলকে"
        ctk.CTkButton(
            hdr,
            text=lbl_step,
            command=self.step_timing_clock,
            fg_color=self.colors["accent_primary"],
            text_color="#000000" if self.colors["mode"] == "light" else "#0F0B1E",
            font=self.fonts["body_bold"],
            corner_radius=8,
            width=120
        ).pack(side="right", padx=4)

        # Academic Metrics Banner (Digital Design Course Equations)
        self.timing_metrics_bar = ctk.CTkFrame(container, fg_color=self.colors["bg_card"], height=48, corner_radius=10, border_width=1, border_color=self.colors["card_border"])
        self.timing_metrics_bar.pack(fill="x", pady=(0, 8))
        self.timing_metrics_bar.pack_propagate(False)

        self.metrics_label = ctk.CTkLabel(
            self.timing_metrics_bar,
            text="Period T = 1000.0 ms | High Time t_H = 500 ms | Prop Delay Δt = 9 ns | Setup t_su = 3 ns | Max Clock f_max = 83.33 MHz",
            font=self.fonts["mono_bold"],
            text_color=self.colors["accent_primary"]
        )
        self.metrics_label.pack(side="left", padx=20)

        # Dual Scrollbar Wrapper
        self.timing_canvas = self.create_scrollable_canvas(container)
        self.timing_canvas.bind("<Configure>", lambda e: self.redraw_timing_oscilloscope())

        self.redraw_timing_oscilloscope()

    def show_custom_calculation_modal(self):
        """Interactive Custom Timing & Delay Calculator Modal"""
        modal = ctk.CTkToplevel(self.root)
        modal.title("Custom Timing & Delay Parameter Calculator")
        modal.geometry("620x650")
        modal.configure(fg_color=self.colors["bg_dark"])
        modal.transient(self.root)
        modal.grab_set()

        lbl_hdr = "🧮 Custom Parameter Calculator" if self.current_lang == "EN" else "🧮 কাস্টম প্যারামিটার ক্যালকুলেটর"
        ctk.CTkLabel(modal, text=lbl_hdr, font=self.fonts["title"], text_color=self.colors["text"]).pack(pady=(20, 5))
        
        lbl_sub = "Compute Clock Period, Max CPU Frequency (f_max), & Timing Slack (T_slack)" if self.current_lang == "EN" else "ক্লক পিরিয়ড, সর্বোচ্চ সিপিইউ ফ্রিকোয়েন্সি (f_max) এবং টাইমিং স্ল্যাক হিসাব করুন"
        ctk.CTkLabel(modal, text=lbl_sub, font=self.fonts["small"], text_color=self.colors["text_muted"]).pack(pady=(0, 15))

        inputs_card = ctk.CTkFrame(modal, fg_color=self.colors["bg_card"], corner_radius=10, border_width=1, border_color=self.colors["card_border"])
        inputs_card.pack(fill="x", padx=25, pady=10)

        # Input Parameter Fields
        fields = [
            ("Clock Frequency f (MHz):", self.clock_freq_hz, "1.0"),
            ("Propagation Delay t_pd (ns):", self.custom_tpd_ns, "9.0"),
            ("Setup Time t_su (ns):", self.custom_tsu_ns, "3.0"),
            ("Hold Time t_h (ns):", self.custom_th_ns, "2.0")
        ]

        entries = {}

        for label_text, var_ref, def_val in fields:
            row = ctk.CTkFrame(inputs_card, fg_color="transparent")
            row.pack(fill="x", padx=15, pady=8)
            ctk.CTkLabel(row, text=label_text, font=self.fonts["body_bold"], text_color=self.colors["text"]).pack(side="left")
            ent = ctk.CTkEntry(row, width=120, font=self.fonts["mono_bold"])
            ent.insert(0, str(var_ref.get()))
            ent.pack(side="right")
            entries[label_text] = ent

        # Results Display Card
        results_card = ctk.CTkFrame(modal, fg_color=self.colors["bg_canvas"], corner_radius=10, border_width=1, border_color=self.colors["card_border"])
        results_card.pack(fill="both", expand=True, padx=25, pady=10)

        lbl_res_hdr = "📊 Computed Calculation Metrics" if self.current_lang == "EN" else "📊 গণনা ফলাফল"
        ctk.CTkLabel(results_card, text=lbl_res_hdr, font=self.fonts["subtitle"], text_color=self.colors["accent_primary"]).pack(anchor="w", padx=15, pady=(10, 5))

        calc_results_label = ctk.CTkLabel(
            results_card,
            text="Click 'Calculate Metrics' to compute...",
            font=self.fonts["mono_bold"],
            text_color=self.colors["text"],
            justify="left"
        )
        calc_results_label.pack(anchor="w", padx=15, pady=10)

        def run_calculation():
            try:
                f_mhz = float(entries["Clock Frequency f (MHz):"].get())
                tpd = float(entries["Propagation Delay t_pd (ns):"].get())
                tsu = float(entries["Setup Time t_su (ns):"].get())
                th = float(entries["Hold Time t_h (ns):"].get())

                self.clock_freq_hz.set(f_mhz)
                self.custom_tpd_ns.set(tpd)
                self.custom_tsu_ns.set(tsu)
                self.custom_th_ns.set(th)

                # Equations
                t_period_ns = 1000.0 / f_mhz if f_mhz > 0 else 0
                thigh_ns = t_period_ns / 2.0
                t_min_ns = tpd + tsu
                f_max_mhz = 1000.0 / t_min_ns if t_min_ns > 0 else 0
                t_slack_ns = t_period_ns - t_min_ns

                violation_str = "⚠️ SETUP TIME VIOLATION! Clock period T is less than T_min." if t_slack_ns < 0 else "✅ TIMING SECURE! No setup/hold violation."

                res_txt = (
                    f"Clock Period T = 1/f = {t_period_ns:.2f} ns\n"
                    f"High / Low Pulse Time (t_H = t_L) = {thigh_ns:.2f} ns\n"
                    f"Min Clock Period (T_min = t_pd + t_su) = {t_min_ns:.2f} ns\n"
                    f"Max CPU Operating Frequency (f_max) = {f_max_mhz:.2f} MHz\n"
                    f"Timing Slack (T_slack = T - T_min) = {t_slack_ns:.2f} ns\n\n"
                    f"{violation_str}"
                )

                calc_results_label.configure(
                    text=res_txt,
                    text_color=self.colors["error"] if t_slack_ns < 0 else self.colors["success"]
                )

                m_txt = f"Period T = {t_period_ns:.1f} ns | High t_H = {thigh_ns:.1f} ns | Prop Delay Δt = {tpd:.1f} ns | Setup t_su = {tsu:.1f} ns | Max Clock f_max = {f_max_mhz:.2f} MHz"
                self.metrics_label.configure(text=m_txt)
                self.redraw_timing_oscilloscope()

            except ValueError:
                messagebox.showerror("Invalid Input", "Please enter valid numeric values for all parameter fields.")

        btn_calc = ctk.CTkButton(
            modal,
            text="🧮 Calculate Metrics",
            command=run_calculation,
            fg_color=self.colors["accent_primary"],
            text_color="#000000" if self.colors["mode"] == "light" else "#0F0B1E",
            font=self.fonts["body_bold"],
            height=38
        )
        btn_calc.pack(fill="x", padx=25, pady=(0, 15))

        run_calculation()

    def on_freq_changed(self, choice):
        hz_val = float(choice.replace(" Hz", ""))
        self.clock_freq_hz.set(hz_val)
        period_ms = (1.0 / hz_val) * 1000.0
        th_ms = period_ms / 2.0
        f_max_mhz = 1000.0 / (self.custom_tpd_ns.get() + self.custom_tsu_ns.get())
        m_txt = f"Period T = {period_ms:.1f} ms | High Time t_H = {th_ms:.1f} ms | Prop Delay Δt = {self.custom_tpd_ns.get():.1f} ns | Setup t_su = {self.custom_tsu_ns.get():.1f} ns | Max Clock f_max = {f_max_mhz:.2f} MHz"
        self.metrics_label.configure(text=m_txt)
        self.redraw_timing_oscilloscope()

    def toggle_auto_clock(self):
        self.auto_clock_running = not self.auto_clock_running
        if self.auto_clock_running:
            lbl_p = "⏸️ Pause Clock" if self.current_lang == "EN" else "⏸️ পজ করুন"
            self.auto_clock_btn.configure(text=lbl_p, fg_color=self.colors["warning"])
            self._auto_clock_loop()
        else:
            lbl_a = "▶️ Auto Pulse" if self.current_lang == "EN" else "▶️ অটো পালস"
            self.auto_clock_btn.configure(text=lbl_a, fg_color=self.colors["accent_secondary"])
            if self.auto_clock_job:
                self.root.after_cancel(self.auto_clock_job)

    def _auto_clock_loop(self):
        if self.auto_clock_running:
            self.step_timing_clock()
            delay_ms = int(1000.0 / self.clock_freq_hz.get())
            self.auto_clock_job = self.root.after(max(50, delay_ms), self._auto_clock_loop)

    def step_timing_clock(self):
        """Automated Binary Test Vector Generator (Guaranteed 100% Pulse Output on Every Click!)"""
        self.master_clk_state = not self.master_clk_state
        self.time_step_count += 1

        in_a = bool((self.time_step_count // 2) % 2)
        in_b = bool((self.time_step_count // 4) % 2)

        target = self.timing_target_var.get()
        out_primary = 0
        out_secondary = 0
        ch1_name, ch2_name, ch3_name, ch4_name = "CLK", "Input A", "Input B", "Output Y"

        if target.startswith("Single Gate"):
            g_name = target.split(": ")[1]
            out_primary = int(self.evaluate_gate(g_name, [in_a, in_b]))
            ch4_name = f"Output Y ({g_name})"

        elif target == "Combinational: Half Adder (S, C)":
            sum_val = evaluate_gate_native_direct("XOR", [in_a, in_b])
            carry_val = evaluate_gate_native_direct("AND", [in_a, in_b])
            out_primary = int(sum_val)
            out_secondary = int(carry_val)
            ch3_name = "Sum (S)"
            ch4_name = "Carry (C)"

        elif target == "Combinational: Full Adder (S, Cout)":
            in_cin = bool((self.time_step_count // 8) % 2)
            sum_val = evaluate_gate_native_direct("XOR", [in_a, in_b, in_cin])
            cout_val = evaluate_gate_native_direct("OR", [evaluate_gate_native_direct("AND", [in_a, in_b]), evaluate_gate_native_direct("AND", [in_cin, evaluate_gate_native_direct("XOR", [in_a, in_b])])])
            out_primary = int(sum_val)
            out_secondary = int(cout_val)
            ch3_name = "Sum (S)"
            ch4_name = "Carry Out (Cout)"

        elif target == "Sequential: D Flip-Flop (CLK, D, Q)":
            in_d = in_a
            if self.master_clk_state:  # Rising Edge of CLK captures D into Q memory
                self.d_flip_flop_q = in_d
            out_primary = int(self.d_flip_flop_q)
            ch2_name = "Data (D)"
            ch3_name = "Memory Q"
            ch4_name = "Memory Q' (Inverse)"
            out_secondary = 1 - out_primary

        elif target == "Sequential: 4-Bit Binary Counter":
            if self.master_clk_state:
                self.counter_4bit_val = (self.counter_4bit_val + 1) % 16
            c_val = self.counter_4bit_val
            ch1_name = f"Q0 (LSB: {(c_val & 1)})"
            ch2_name = f"Q1 (Bit 1: {((c_val >> 1) & 1)})"
            ch3_name = f"Q2 (Bit 2: {((c_val >> 2) & 1)})"
            ch4_name = f"Q3 (MSB: {((c_val >> 3) & 1)})"
            in_a = (c_val >> 1) & 1
            in_b = (c_val >> 2) & 1
            out_primary = (c_val >> 3) & 1

        self.timing_history.append({
            "step": self.time_step_count,
            "ch1": int(self.master_clk_state) if not target.endswith("Counter") else (self.counter_4bit_val & 1),
            "ch2": int(in_a),
            "ch3": int(out_primary if target.startswith("Half") or target.startswith("Full") or target.startswith("Sequential") else in_b),
            "ch4": int(out_secondary if (target.startswith("Half") or target.startswith("Full") or target.startswith("Sequential")) else out_primary),
            "names": (ch1_name, ch2_name, ch3_name, ch4_name)
        })

        if len(self.timing_history) > 16:
            self.timing_history.pop(0)

        if hasattr(self, "timing_canvas") and self.timing_canvas and self.timing_canvas.winfo_exists():
            self.redraw_timing_oscilloscope()

    def record_timing_step(self, inputs, output):
        self.step_timing_clock()

    def clear_timing_history(self):
        self.timing_history.clear()
        self.time_step_count = 0
        self.master_clk_state = False
        self.d_flip_flop_q = False
        self.counter_4bit_val = 0
        self.redraw_timing_oscilloscope()

    def redraw_timing_oscilloscope(self):
        """CRT Phosphor Digital Oscilloscope & Logic Timing Analyzer Canvas Renderer with Clean Binary Labels"""
        if not self.timing_canvas or not self.timing_canvas.winfo_exists():
            return

        self.timing_canvas.delete("all")
        self.root.update_idletasks()
        cw = max(self.timing_canvas.winfo_width(), 1000)
        ch = max(self.timing_canvas.winfo_height(), 520)

        # Update Canvas Scrollregion
        self.timing_canvas.configure(scrollregion=(0, 0, cw, ch))

        self.draw_canvas_grid(self.timing_canvas, cw, ch)

        if self.timing_history:
            names = self.timing_history[-1].get("names", ("CLK", "Input A", "Input B", "Output Y"))
        else:
            names = ("CLK (Master Clock)", "Input A", "Input B", "Output Y")

        chan_height = (ch - 60) // 4
        ox = 180

        for i, ch_name in enumerate(names):
            cy_base = 40 + i * chan_height + chan_height // 2
            clr = self.colors["accent_primary"] if i in [0, 3] else self.colors["text"]

            self.timing_canvas.create_text(85, cy_base - 10, text=ch_name, fill=clr, font=self.fonts["mono_bold"])
            self.timing_canvas.create_text(165, cy_base - 20, text="+5V (1)", fill=self.colors["text_muted"], font=self.fonts["small"])
            self.timing_canvas.create_text(165, cy_base + 15, text="0V (0)", fill=self.colors["text_muted"], font=self.fonts["small"])
            self.timing_canvas.create_line(ox, cy_base + 15, cw - 40, cy_base + 15, fill=self.colors["wire_inactive"], width=1, dash=(4, 4))

        if not self.timing_history:
            empty_msg = "No signal history recorded yet.\nClick 'Step CLK Pulse' or 'Auto Pulse' to run the test vector generator!" if self.current_lang == "EN" else "কোনো সিগন্যাল রেকর্ড করা হয়নি।\n'স্টেপ সিএলকে পালস' বা 'অটো পালস' চাপুন!"
            self.timing_canvas.create_text(cw // 2, ch // 2, text=empty_msg, fill=self.colors["text_muted"], font=self.fonts["subtitle"], justify="center")
            return

        step_w = (cw - ox - 60) / max(15, len(self.timing_history))

        for t_idx, step_data in enumerate(self.timing_history):
            tx = ox + t_idx * step_w + step_w / 2
            self.timing_canvas.create_text(tx, 20, text=f"t{step_data['step']}", fill=self.colors["accent_primary"], font=self.fonts["small"])

        for ch_idx, ch_key in enumerate(["ch1", "ch2", "ch3", "ch4"]):
            cy_base = 40 + ch_idx * chan_height + chan_height // 2
            y_high = cy_base - 20
            y_low = cy_base + 15
            wave_clr = self.colors["accent_primary"] if ch_idx in [0, 3] else self.colors["accent_secondary"]

            points = []
            for t_idx, step_data in enumerate(self.timing_history):
                val = step_data.get(ch_key, 0)
                x = ox + t_idx * step_w
                y = y_high if val == 1 else y_low

                if t_idx > 0:
                    prev_val = self.timing_history[t_idx - 1].get(ch_key, 0)
                    prev_y = y_high if prev_val == 1 else y_low
                    points.extend([x, prev_y, x, y])

                    if val > prev_val:
                        self.timing_canvas.create_text(x, cy_base - 28, text="↑ 1", fill=self.colors["success"], font=self.fonts["mono_bold"])
                    elif val < prev_val:
                        self.timing_canvas.create_text(x, cy_base + 22, text="↓ 0", fill=self.colors["warning"], font=self.fonts["mono_bold"])

                points.extend([x, y, x + step_w, y])

            if len(points) >= 4:
                self.timing_canvas.create_line(*points, fill=self.colors["wire_active_glow"], width=7, capstyle=tk.ROUND)
                self.timing_canvas.create_line(*points, fill=wave_clr, width=3, capstyle=tk.ROUND)

    # =========================================================================
    # TAB 8: 8-BIT CPU VON NEUMANN ARCHITECTURE SIMULATOR (INTERACTIVE & ANIMATED BUS)
    # =========================================================================
    def build_tab_cpu_architecture(self):
        container = ctk.CTkFrame(self.tab_cpu, fg_color="transparent")
        container.pack(fill="both", expand=True)

        left_box = ctk.CTkScrollableFrame(container, width=370, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        left_box.pack(side="left", fill="both", padx=(0, 12), pady=5)

        lbl_hdr = "8-Bit SAP-1 Computer RAM" if self.current_lang == "EN" else "৮-বিট সিপিইউ র‍্যাম মেমোরি"
        ctk.CTkLabel(left_box, text=lbl_hdr, font=self.fonts["subtitle"], text_color=self.colors["text"]).pack(pady=(14, 4))

        lbl_sub_ram = "Click any RAM row below to edit assembly / hex!" if self.current_lang == "EN" else "নিচের যেকোনো র‍্যাম রো-তে ক্লিক করে এডিট করুন!"
        ctk.CTkLabel(left_box, text=lbl_sub_ram, font=self.fonts["small"], text_color=self.colors["text_muted"]).pack(pady=(0, 6))

        # Controls
        ctrl_frame = ctk.CTkFrame(left_box, fg_color="transparent")
        ctrl_frame.pack(fill="x", padx=10, pady=4)

        lbl_step_cpu = "⚡ Step Micro-Op" if self.current_lang == "EN" else "⚡ স্টেপ মাইক্রো-অপ"
        ctk.CTkButton(
            ctrl_frame,
            text=lbl_step_cpu,
            command=self.step_cpu_clock,
            fg_color=self.colors["accent_primary"],
            text_color="#000000" if self.colors["mode"] == "light" else "#0F0B1E",
            font=self.fonts["body_bold"],
            width=110,
            corner_radius=8
        ).pack(side="left", padx=2)

        lbl_auto_cpu = "▶️ Auto Run" if self.current_lang == "EN" else "▶️ অটো রান"
        self.cpu_auto_btn = ctk.CTkButton(
            ctrl_frame,
            text=lbl_auto_cpu,
            command=self.toggle_cpu_auto_run,
            fg_color=self.colors["accent_secondary"],
            font=self.fonts["body_bold"],
            width=100,
            corner_radius=8
        )
        self.cpu_auto_btn.pack(side="left", padx=2)

        lbl_rst_cpu = "🔄 Reset" if self.current_lang == "EN" else "🔄 রিসেট"
        ctk.CTkButton(
            ctrl_frame,
            text=lbl_rst_cpu,
            command=self.reset_cpu_architecture,
            fg_color=self.colors["error"],
            font=self.fonts["body_bold"],
            width=80,
            corner_radius=8
        ).pack(side="right", padx=2)

        # RAM Memory Table
        ram_frame = ctk.CTkScrollableFrame(left_box, fg_color=self.colors["bg_dark"], corner_radius=10)
        ram_frame.pack(fill="both", expand=True, padx=12, pady=8)

        self.cpu_ram_labels = []
        opcodes_map = {0x1: "LDA", 0x2: "ADD", 0x3: "SUB", 0xE: "OUT", 0xF: "HLT"}

        hdr_f = ctk.CTkFrame(ram_frame, fg_color=self.colors["accent_primary"], corner_radius=6)
        hdr_f.pack(fill="x", pady=2)
        ctk.CTkLabel(hdr_f, text="Addr", font=self.fonts["small"], text_color="#000000", width=40).pack(side="left", padx=2)
        ctk.CTkLabel(hdr_f, text="Hex", font=self.fonts["small"], text_color="#000000", width=50).pack(side="left", padx=2)
        ctk.CTkLabel(hdr_f, text="Binary", font=self.fonts["small"], text_color="#000000", width=80).pack(side="left", padx=2)
        ctk.CTkLabel(hdr_f, text="Assembly", font=self.fonts["small"], text_color="#000000", width=90).pack(side="left", padx=2)

        for i in range(16):
            val = self.cpu_ram[i]
            op = (val >> 4) & 0xF
            arg = val & 0xF
            asm_str = f"{opcodes_map.get(op, 'DATA')} {arg}" if op in opcodes_map else f"DATA {val}"

            row_f = ctk.CTkFrame(ram_frame, fg_color=self.colors["bg_card"] if i != self.cpu_pc else self.colors["wire_active_glow"])
            row_f.pack(fill="x", pady=1)

            lbl_a = ctk.CTkLabel(row_f, text=f"{i:02d}", font=self.fonts["mono"], width=40)
            lbl_a.pack(side="left", padx=2)
            lbl_h = ctk.CTkLabel(row_f, text=f"0x{val:02X}", font=self.fonts["mono"], width=50)
            lbl_h.pack(side="left", padx=2)
            lbl_b = ctk.CTkLabel(row_f, text=f"{val:08b}", font=self.fonts["small"], width=80)
            lbl_b.pack(side="left", padx=2)
            lbl_m = ctk.CTkLabel(row_f, text=asm_str, font=self.fonts["mono_bold"], text_color=self.colors["accent_primary"], width=90)
            lbl_m.pack(side="left", padx=2)

            # Bind row click to edit RAM modal
            for w in [row_f, lbl_a, lbl_h, lbl_b, lbl_m]:
                w.bind("<Button-1>", lambda e, addr=i: self.edit_ram_modal(addr))

            self.cpu_ram_labels.append((row_f, lbl_h, lbl_b, lbl_m))

        right_box = ctk.CTkFrame(container, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        right_box.pack(side="right", fill="both", expand=True, pady=5)

        self.cpu_title_label = ctk.CTkLabel(right_box, text="8-Bit CPU Architecture Data Bus Visualizer", font=self.fonts["title"], text_color=self.colors["text"])
        self.cpu_title_label.pack(pady=12)

        # Dual Scrollbar Wrapper
        self.cpu_canvas = self.create_scrollable_canvas(right_box)
        self.cpu_canvas.bind("<Configure>", lambda e: self.redraw_cpu_architecture())

        self.redraw_cpu_architecture()

    def edit_ram_modal(self, addr):
        modal = ctk.CTkToplevel(self.root)
        modal.title(f"Edit RAM Memory Address {addr:02d}")
        modal.geometry("380x280")
        modal.configure(fg_color=self.colors["bg_dark"])
        modal.transient(self.root)
        modal.grab_set()

        ctk.CTkLabel(modal, text=f"Edit RAM Address {addr:02d} (0x{addr:01X})", font=self.fonts["title"], text_color=self.colors["text"]).pack(pady=15)
        
        row_e = ctk.CTkFrame(modal, fg_color="transparent")
        row_e.pack(fill="x", padx=20, pady=10)
        ctk.CTkLabel(row_e, text="Byte Value (Decimal 0-255 or 0xHex):", font=self.fonts["body_bold"]).pack(anchor="w")
        ent = ctk.CTkEntry(row_e, font=self.fonts["mono_bold"])
        ent.insert(0, str(self.cpu_ram[addr]))
        ent.pack(fill="x", pady=5)

        def save_ram():
            try:
                txt = ent.get().strip()
                v = int(txt, 16) if txt.startswith("0x") else int(txt)
                if 0 <= v <= 255:
                    self.cpu_ram[addr] = v
                    self.update_cpu_ram_ui()
                    self.redraw_cpu_architecture()
                    modal.destroy()
                else:
                    messagebox.showerror("Error", "Byte value must be between 0 and 255.")
            except ValueError:
                messagebox.showerror("Error", "Invalid number format.")

        ctk.CTkButton(modal, text="💾 Save RAM Byte", command=save_ram, fg_color=self.colors["accent_primary"], text_color="#000000", font=self.fonts["body_bold"]).pack(pady=15)

    def toggle_cpu_auto_run(self):
        self.cpu_auto_running = not self.cpu_auto_running
        if self.cpu_auto_running:
            self.cpu_auto_btn.configure(text="⏸️ Pause", fg_color=self.colors["warning"])
            self._cpu_auto_loop()
        else:
            self.cpu_auto_btn.configure(text="▶️ Auto Run", fg_color=self.colors["accent_secondary"])
            if self.cpu_auto_job:
                self.root.after_cancel(self.cpu_auto_job)

    def _cpu_auto_loop(self):
        if self.cpu_auto_running and not self.cpu_is_halted:
            self.step_cpu_clock()
            self.cpu_auto_job = self.root.after(600, self._cpu_auto_loop)
        elif self.cpu_is_halted:
            self.cpu_auto_running = False
            self.cpu_auto_btn.configure(text="▶️ Auto Run", fg_color=self.colors["accent_secondary"])

    def step_cpu_clock(self):
        if self.cpu_is_halted:
            messagebox.showinfo("CPU Halted", "CPU execution reached HLT opcode! Click 'Reset CPU' to restart.")
            return

        # SAP-1 Micro-Instruction Machine Cycle (Fetch T1-T3 -> Execute T4-T6)
        if self.cpu_stage == "FETCH_T1": # PC -> MAR
            self.cpu_mar = self.cpu_pc
            self.cpu_bus = self.cpu_pc
            self.cpu_active_bus_route = ("Program Counter (PC)", "Memory Addr (MAR)", self.cpu_pc)
            self.cpu_stage = "FETCH_T2"

        elif self.cpu_stage == "FETCH_T2": # RAM[MAR] -> IR, PC++
            self.cpu_ir = self.cpu_ram[self.cpu_mar]
            self.cpu_bus = self.cpu_ir
            self.cpu_active_bus_route = ("RAM Memory", "Instruction Reg (IR)", self.cpu_ir)
            self.cpu_pc = (self.cpu_pc + 1) % 16
            self.cpu_stage = "FETCH_T3"

        elif self.cpu_stage == "FETCH_T3": # Decode IR
            self.cpu_active_bus_route = None
            self.cpu_stage = "EXEC_T4"

        elif self.cpu_stage == "EXEC_T4": # Execute T4
            op = (self.cpu_ir >> 4) & 0xF
            arg = self.cpu_ir & 0xF
            if op == 0x1: # LDA arg
                self.cpu_mar = arg
                self.cpu_bus = arg
                self.cpu_active_bus_route = ("Instruction Reg (IR)", "Memory Addr (MAR)", arg)
            elif op in [0x2, 0x3]: # ADD/SUB arg
                self.cpu_mar = arg
                self.cpu_bus = arg
                self.cpu_active_bus_route = ("Instruction Reg (IR)", "Memory Addr (MAR)", arg)
            elif op == 0xE: # OUT
                self.cpu_out_reg = self.cpu_acc
                self.cpu_bus = self.cpu_acc
                self.cpu_active_bus_route = ("Accumulator (ACC)", "Output Display Reg", self.cpu_acc)
            elif op == 0xF: # HLT
                self.cpu_is_halted = True
                self.cpu_active_bus_route = None
            self.cpu_stage = "EXEC_T5"

        elif self.cpu_stage == "EXEC_T5": # Execute T5
            op = (self.cpu_ir >> 4) & 0xF
            if op == 0x1: # LDA
                self.cpu_acc = self.cpu_ram[self.cpu_mar]
                self.cpu_bus = self.cpu_acc
                self.cpu_active_bus_route = ("RAM Memory", "Accumulator (ACC)", self.cpu_acc)
            elif op == 0x2: # ADD
                self.cpu_b_reg = self.cpu_ram[self.cpu_mar]
                self.cpu_bus = self.cpu_b_reg
                self.cpu_acc = (self.cpu_acc + self.cpu_b_reg) & 0xFF
                self.cpu_active_bus_route = ("RAM Memory", "B Register", self.cpu_b_reg)
            elif op == 0x3: # SUB
                self.cpu_b_reg = self.cpu_ram[self.cpu_mar]
                self.cpu_bus = self.cpu_b_reg
                self.cpu_acc = (self.cpu_acc - self.cpu_b_reg) & 0xFF
                self.cpu_active_bus_route = ("RAM Memory", "B Register", self.cpu_b_reg)
            self.cpu_stage = "FETCH_T1"

        self.update_cpu_ram_ui()
        self.redraw_cpu_architecture()

    def reset_cpu_architecture(self):
        self.cpu_pc = 0
        self.cpu_mar = 0
        self.cpu_ir = 0
        self.cpu_acc = 0
        self.cpu_b_reg = 0
        self.cpu_out_reg = 0
        self.cpu_bus = 0
        self.cpu_stage = "FETCH_T1"
        self.cpu_is_halted = False
        self.cpu_active_bus_route = None
        if self.cpu_auto_running:
            self.toggle_cpu_auto_run()
        self.update_cpu_ram_ui()
        self.redraw_cpu_architecture()

    def update_cpu_ram_ui(self):
        opcodes_map = {0x1: "LDA", 0x2: "ADD", 0x3: "SUB", 0xE: "OUT", 0xF: "HLT"}
        for i, (row_f, lbl_h, lbl_b, lbl_m) in enumerate(self.cpu_ram_labels):
            val = self.cpu_ram[i]
            op = (val >> 4) & 0xF
            arg = val & 0xF
            asm_str = f"{opcodes_map.get(op, 'DATA')} {arg}" if op in opcodes_map else f"DATA {val}"

            row_f.configure(fg_color=self.colors["accent_secondary"] if i == self.cpu_pc else self.colors["bg_card"])
            lbl_h.configure(text=f"0x{val:02X}")
            lbl_b.configure(text=f"{val:08b}")
            lbl_m.configure(text=asm_str)

    def redraw_cpu_architecture(self):
        if not self.cpu_canvas or not self.cpu_canvas.winfo_exists():
            return

        self.cpu_canvas.delete("all")
        self.root.update_idletasks()
        cw = max(self.cpu_canvas.winfo_width(), 950)
        ch = max(self.cpu_canvas.winfo_height(), 560)

        # Update Canvas Scrollregion
        self.cpu_canvas.configure(scrollregion=(0, 0, cw, ch))

        self.draw_canvas_grid(self.cpu_canvas, cw, ch)
        cx, cy = cw // 2, ch // 2

        # Central 8-Bit Data Bus Highway
        bus_y = cy
        self.cpu_canvas.create_line(80, bus_y, cw - 80, bus_y, fill=self.colors["accent_primary"], width=12, capstyle=tk.ROUND)
        self.cpu_canvas.create_text(cx, bus_y - 22, text=f"🚌 8-BIT CENTRAL DATA BUS (Val: 0b{self.cpu_bus:08b} | 0x{self.cpu_bus:02X} | Dec: {self.cpu_bus})", fill=self.colors["accent_primary"], font=self.fonts["mono_bold"])

        # CPU Modules Blocks
        modules = [
            ("Program Counter (PC)", f"{self.cpu_pc:04b}", 130, cy - 140, self.colors["accent_primary"]),
            ("Memory Addr (MAR)", f"{self.cpu_mar:04b}", 310, cy - 140, self.colors["accent_secondary"]),
            ("Instruction Reg (IR)", f"0x{self.cpu_ir:02X}", 490, cy - 140, self.colors["accent_tertiary"]),
            ("Accumulator (ACC)", f"0x{self.cpu_acc:02X} ({self.cpu_acc})", 220, cy + 140, self.colors["success"]),
            ("8-Bit ALU Engine", f"Op: {(self.cpu_ir>>4)&0xF:X}", 400, cy + 140, self.colors["warning"]),
            ("B Register", f"0x{self.cpu_b_reg:02X}", 580, cy + 140, self.colors["accent_primary"]),
            ("Output Display Reg", f"VAL: {self.cpu_out_reg}", 760, cy - 140, self.colors["error"])
        ]

        for name, val_str, bx, by, clr in modules:
            is_source = (self.cpu_active_bus_route and self.cpu_active_bus_route[0] == name)
            is_dest = (self.cpu_active_bus_route and self.cpu_active_bus_route[1] == name)

            outline_clr = self.colors["success"] if (is_source or is_dest) else clr
            border_w = 5 if (is_source or is_dest) else 3

            self.cpu_canvas.create_rectangle(bx - 70, by - 35, bx + 70, by + 35, fill=self.colors["bg_card"], outline=outline_clr, width=border_w)
            self.cpu_canvas.create_text(bx, by - 12, text=name, fill=self.colors["text"], font=self.fonts["small"])
            self.cpu_canvas.create_text(bx, by + 12, text=val_str, fill=clr, font=self.fonts["mono_bold"])

            # Connecting Bus Wires
            target_y = bus_y - 6 if by < bus_y else bus_y + 6
            wire_clr = self.colors["success"] if (is_source or is_dest) else clr
            wire_w = 5 if (is_source or is_dest) else 3

            self.cpu_canvas.create_line(bx, by + (35 if by < bus_y else -35), bx, target_y, fill=wire_clr, width=wire_w)
            self.cpu_canvas.create_oval(bx - 5, target_y - 5, bx + 5, target_y + 5, fill=wire_clr, outline="")

            # Draw Animated Bus Data Packets moving along active route
            if is_source or is_dest:
                py = (by + target_y) // 2
                self.cpu_canvas.create_oval(bx - 12, py - 12, bx + 12, py + 12, fill=self.colors["wire_active_glow"], outline=self.colors["success"], width=2)
                self.cpu_canvas.create_text(bx, py, text=f"0x{self.cpu_bus:02X}", fill=self.colors["success"], font=self.fonts["small"])

        # Stage Banner
        st_txt = f"Current Stage: {self.cpu_stage} | Halting: {self.cpu_is_halted}"
        self.cpu_canvas.create_text(cx, 30, text=st_txt, fill=self.colors["accent_primary"], font=self.fonts["title"])

        if self.cpu_active_bus_route:
            src, dst, val = self.cpu_active_bus_route
            bus_msg = f"⚡ Active Bus Flow: [{src}] ──( 0x{val:02X} / 0b{val:08b} )──► [{dst}]"
            self.cpu_canvas.create_text(cx, ch - 25, text=bus_msg, fill=self.colors["success"], font=self.fonts["mono_bold"])

    # =========================================================================
    # TAB 9: SEQUENTIAL LOGIC, SHIFT REGISTERS & FINITE STATE MACHINE (FSM)
    # =========================================================================
    def build_tab_sequential_fsm(self):
        container = ctk.CTkFrame(self.tab_fsm, fg_color="transparent")
        container.pack(fill="both", expand=True)

        left_col = ctk.CTkScrollableFrame(container, width=340, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        left_col.pack(side="left", fill="both", padx=(0, 12), pady=5)

        lbl_hdr = "Sequential Logic Config" if self.current_lang == "EN" else "সিক্যুয়েন্সিয়াল সার্কিট কনফিগারেশন"
        ctk.CTkLabel(left_col, text=lbl_hdr, font=self.fonts["subtitle"], text_color=self.colors["text"]).pack(pady=(18, 10))

        modes = [
            "4-Bit SISO Shift Register", "4-Bit SIPO Shift Register", "4-Bit PIPO Shift Register",
            "4-Bit Ring Counter", "4-Bit Johnson Counter", "FSM Sequence Detector (1011)"
        ]

        fsm_dropdown = ctk.CTkOptionMenu(
            left_col,
            values=modes,
            variable=self.fsm_mode_var,
            command=lambda e: self.redraw_fsm_circuit(),
            width=290,
            height=36,
            corner_radius=8,
            fg_color=self.colors["bg_dark"],
            button_color=self.colors["accent_primary"],
            button_hover_color=self.colors["accent_hover"],
            text_color=self.colors["text"]
        )
        fsm_dropdown.pack(pady=10, padx=15)

        row_in = ctk.CTkFrame(left_col, fg_color="transparent")
        row_in.pack(fill="x", padx=20, pady=10)
        ctk.CTkLabel(row_in, text="Serial Data Input (D):", font=self.fonts["body_bold"], text_color=self.colors["text"]).pack(side="left")
        ctk.CTkSwitch(row_in, text="", variable=self.fsm_serial_in, command=self.redraw_fsm_circuit, width=45, progress_color=self.colors["accent_primary"]).pack(side="right")

        btn_shift = "⚡ Shift / Clock Tick" if self.current_lang == "EN" else "⚡ শিফট / ক্লক পালস"
        ctk.CTkButton(
            left_col,
            text=btn_shift,
            command=self.step_fsm_clock,
            fg_color=self.colors["accent_primary"],
            text_color="#000000" if self.colors["mode"] == "light" else "#0F0B1E",
            font=self.fonts["body_bold"],
            height=40,
            width=290,
            corner_radius=8
        ).pack(pady=12, padx=15)

        right_col = ctk.CTkFrame(container, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        right_col.pack(side="right", fill="both", expand=True, pady=5)

        self.fsm_title_label = ctk.CTkLabel(right_col, text="4-Bit Serial-In Serial-Out (SISO) Shift Register", font=self.fonts["title"], text_color=self.colors["text"])
        self.fsm_title_label.pack(pady=12)

        # Dual Scrollbar Wrapper
        self.fsm_canvas = self.create_scrollable_canvas(right_col)
        self.fsm_canvas.bind("<Configure>", lambda e: self.redraw_fsm_circuit())

        self.redraw_fsm_circuit()

    def step_fsm_clock(self):
        mode = self.fsm_mode_var.get()
        sin = self.fsm_serial_in.get()
        old_state = self.fsm_state

        if mode.startswith("4-Bit SISO") or mode.startswith("4-Bit SIPO"):
            self.fsm_bits = [sin, self.fsm_bits[0], self.fsm_bits[1], self.fsm_bits[2]]
        elif mode.startswith("4-Bit PIPO"):
            self.fsm_bits = [sin, not sin, sin, not sin]
        elif mode == "4-Bit Ring Counter":
            if not any(self.fsm_bits):
                self.fsm_bits = [True, False, False, False]
            else:
                self.fsm_bits = [self.fsm_bits[3], self.fsm_bits[0], self.fsm_bits[1], self.fsm_bits[2]]
        elif mode == "4-Bit Johnson Counter":
            self.fsm_bits = [not self.fsm_bits[3], self.fsm_bits[0], self.fsm_bits[1], self.fsm_bits[2]]
        elif mode.startswith("FSM"):
            # Sequence Detector for 1011
            out_z = 0
            if self.fsm_state == "S0":
                self.fsm_state = "S1" if sin else "S0"
            elif self.fsm_state == "S1":
                self.fsm_state = "S2" if not sin else "S1"
            elif self.fsm_state == "S2":
                self.fsm_state = "S3" if sin else "S0"
            elif self.fsm_state == "S3":
                if sin:
                    self.fsm_state = "S1"
                    out_z = 1 # 1011 Sequence Detected!
                else:
                    self.fsm_state = "S0"
            self.fsm_last_transition = (old_state, self.fsm_state, int(sin), out_z)

        self.redraw_fsm_circuit()

    def redraw_fsm_circuit(self):
        if not self.fsm_canvas or not self.fsm_canvas.winfo_exists():
            return

        self.fsm_canvas.delete("all")
        self.root.update_idletasks()
        cw = max(self.fsm_canvas.winfo_width(), 900)
        ch = max(self.fsm_canvas.winfo_height(), 520)

        # Update Canvas Scrollregion
        self.fsm_canvas.configure(scrollregion=(0, 0, cw, ch))

        self.draw_canvas_grid(self.fsm_canvas, cw, ch)

        mode = self.fsm_mode_var.get()
        self.fsm_title_label.configure(text=mode)
        cx, cy = cw // 2, ch // 2

        if not mode.startswith("FSM"):
            sin = self.fsm_serial_in.get()
            # Draw 4 D Flip-Flops Chained Together with Internal Terminals D, CLK, Q, Q'
            for i in range(4):
                bx = cx + (i - 1.5) * 170
                val = self.fsm_bits[i]
                clr = self.colors["success"] if val else self.colors["accent_primary"]

                # Flip-Flop Box
                self.fsm_canvas.create_rectangle(bx - 60, cy - 70, bx + 60, cy + 70, fill=self.colors["bg_card"], outline=clr, width=3)
                self.fsm_canvas.create_text(bx, cy - 48, text=f"D FLIP-FLOP {i}", fill=self.colors["text"], font=self.fonts["mono_bold"])
                
                # Pins
                self.fsm_canvas.create_text(bx - 42, cy - 20, text="D", fill=self.colors["accent_secondary"], font=self.fonts["mono_bold"])
                self.fsm_canvas.create_text(bx + 42, cy - 20, text="Q", fill=self.colors["success"], font=self.fonts["mono_bold"])
                self.fsm_canvas.create_text(bx + 42, cy + 20, text="Q'", fill=self.colors["warning"], font=self.fonts["mono_bold"])

                # Big Bit Value
                self.fsm_canvas.create_text(bx, cy, text=f"{int(val)}", fill=clr, font=("Consolas", 28, "bold"))

                # Chain Shift Wires
                if i < 3:
                    next_bx = cx + (i + 1 - 1.5) * 170
                    self.fsm_canvas.create_line(bx + 60, cy - 20, next_bx - 60, cy - 20, fill=clr, width=4)
                    self.fsm_canvas.create_text(bx + 85, cy - 32, text=f"shift {int(val)}", fill=clr, font=self.fonts["small"])

            # Serial Data Input Wire into FF0
            in_clr = self.colors["success"] if sin else self.colors["wire_inactive"]
            ff0_x = cx - 1.5 * 170
            self.fsm_canvas.create_line(ff0_x - 140, cy - 20, ff0_x - 60, cy - 20, fill=in_clr, width=4)
            self.draw_3d_led_node(self.fsm_canvas, ff0_x - 140, cy - 20, sin, "Serial In (D)", is_input=True)

            # Master Clock Bus Line
            self.fsm_canvas.create_line(cx - 320, cy + 130, cx + 320, cy + 130, fill=self.colors["accent_secondary"], width=4)
            self.fsm_canvas.create_text(cx - 350, cy + 130, text="⚡ CLK", fill=self.colors["accent_secondary"], font=self.fonts["mono_bold"])
            for i in range(4):
                bx = cx + (i - 1.5) * 170
                self.fsm_canvas.create_line(bx, cy + 130, bx, cy + 70, fill=self.colors["accent_secondary"], width=3)

        else: # FSM Diagram Bubbles (S0, S1, S2, S3) & Directed Transition Arcs
            states = [("S0", cx - 220, cy), ("S1", cx - 70, cy), ("S2", cx + 70, cy), ("S3", cx + 220, cy)]
            
            # Transition Arcs between States
            transitions = [
                ("S0", "S1", "1/0", cy - 50),
                ("S1", "S2", "0/0", cy - 50),
                ("S2", "S3", "1/0", cy - 50),
                ("S3", "S1", "1/1 🎉", cy + 50),
                ("S3", "S0", "0/0", cy + 80),
                ("S0", "S0", "0/0", cy - 80),
                ("S1", "S1", "1/0", cy - 80)
            ]

            for s1, s2, lbl, arc_y in transitions:
                st1 = next(st for st in states if st[0] == s1)
                st2 = next(st for st in states if st[0] == s2)
                x1, x2 = st1[1], st2[1]
                
                is_last = (self.fsm_last_transition and self.fsm_last_transition[0] == s1 and self.fsm_last_transition[1] == s2)
                arc_clr = self.colors["success"] if is_last else self.colors["wire_inactive"]
                arc_w = 4 if is_last else 2

                if x1 == x2: # Self Loop
                    self.fsm_canvas.create_arc(x1 - 30, arc_y - 20, x1 + 30, arc_y + 20, start=0, extent=180, style="arc", outline=arc_clr, width=arc_w)
                    self.fsm_canvas.create_text(x1, arc_y - 15, text=lbl, fill=arc_clr, font=self.fonts["small"])
                else:
                    self.fsm_canvas.create_line(x1, cy, (x1 + x2) // 2, arc_y, x2, cy, smooth=True, fill=arc_clr, width=arc_w)
                    self.fsm_canvas.create_text((x1 + x2) // 2, arc_y - 12, text=lbl, fill=arc_clr, font=self.fonts["small"])

            for s_name, sx, sy in states:
                is_active = (self.fsm_state == s_name)
                fill_clr = self.colors["accent_primary"] if is_active else self.colors["bg_card"]
                txt_clr = "#000000" if (is_active and self.colors["mode"] == "light") else self.colors["text"]

                self.fsm_canvas.create_oval(sx - 35, sy - 35, sx + 35, sy + 35, fill=fill_clr, outline=self.colors["accent_secondary"], width=3)
                self.fsm_canvas.create_text(sx, sy, text=s_name, fill=txt_clr, font=self.fonts["title"])

            st_msg = f"FSM Sequence Detector (1011) | Current Active State: {self.fsm_state}"
            if self.fsm_last_transition and self.fsm_last_transition[3] == 1:
                st_msg += "  🎉 SEQUENCE 1011 DETECTED! Output Z = 1"
            self.fsm_canvas.create_text(cx, cy + 140, text=st_msg, fill=self.colors["accent_primary"], font=self.fonts["subtitle"])

    # =========================================================================
    # TAB 10: IEEE 754 32-BIT FLOATING POINT & MULTI-BASE CONVERTER (VISUAL BITFIELD)
    # =========================================================================
    def build_tab_ieee_converter(self):
        container = ctk.CTkScrollableFrame(self.tab_ieee, fg_color="transparent")
        container.pack(fill="both", expand=True)

        top_card = ctk.CTkFrame(container, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        top_card.pack(fill="x", pady=(0, 12))

        lbl_hdr = "IEEE 754 32-Bit Single Precision Floating Point Converter" if self.current_lang == "EN" else "আইইইই ৭৫৪ ৩২-বিট ফ্লোটিং পয়েন্ট কনভার্টার"
        ctk.CTkLabel(top_card, text=lbl_hdr, font=self.fonts["title"], text_color=self.colors["text"]).pack(anchor="w", padx=20, pady=(14, 4))

        input_row = ctk.CTkFrame(top_card, fg_color="transparent")
        input_row.pack(fill="x", padx=20, pady=(0, 14))

        ctk.CTkLabel(input_row, text="Enter Decimal Real Number:", font=self.fonts["body_bold"], text_color=self.colors["text"]).pack(side="left", padx=(0, 10))
        
        self.ieee_entry = ctk.CTkEntry(input_row, width=220, font=self.fonts["mono_bold"])
        self.ieee_entry.insert(0, "-42.625")
        self.ieee_entry.pack(side="left", padx=5)
        self.ieee_entry.bind("<KeyRelease>", lambda e: self.convert_ieee_754())

        btn_conv = "🔢 Convert IEEE 754" if self.current_lang == "EN" else "🔢 আইইইই ৭৫৪ কনভার্ট করুন"
        ctk.CTkButton(
            input_row,
            text=btn_conv,
            command=self.convert_ieee_754,
            fg_color=self.colors["accent_primary"],
            text_color="#000000" if self.colors["mode"] == "light" else "#0F0B1E",
            font=self.fonts["body_bold"],
            height=36
        ).pack(side="left", padx=12)

        # IEEE 754 Text Breakdown Cards
        self.ieee_results_card = ctk.CTkFrame(container, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        self.ieee_results_card.pack(fill="x", pady=(0, 12))

        self.ieee_sign_lbl = ctk.CTkLabel(self.ieee_results_card, text="Sign (1 Bit): 0", font=self.fonts["mono_bold"], text_color=self.colors["error"])
        self.ieee_sign_lbl.pack(anchor="w", padx=20, pady=(10, 2))

        self.ieee_exp_lbl = ctk.CTkLabel(self.ieee_results_card, text="Biased Exponent (8 Bits): 00000000", font=self.fonts["mono_bold"], text_color=self.colors["accent_secondary"])
        self.ieee_exp_lbl.pack(anchor="w", padx=20, pady=2)

        self.ieee_mant_lbl = ctk.CTkLabel(self.ieee_results_card, text="Mantissa / Fraction (23 Bits): 00000000000000000000000", font=self.fonts["mono_bold"], text_color=self.colors["accent_primary"])
        self.ieee_mant_lbl.pack(anchor="w", padx=20, pady=(2, 10))

        # Visual Bitfield Canvas Box
        canvas_box = ctk.CTkFrame(container, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        canvas_box.pack(fill="x", pady=(0, 12))

        self.ieee_canvas = tk.Canvas(canvas_box, height=130, bg=self.colors["bg_canvas"], highlightthickness=0)
        self.ieee_canvas.pack(fill="x", expand=True, padx=10, pady=10)

        # Multi-Base Converter Section
        base_card = ctk.CTkFrame(container, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        base_card.pack(fill="both", expand=True)

        lbl_base_hdr = "Multi-Base Number System & Complement Suite" if self.current_lang == "EN" else "মাল্টি-বেস সংখ্যা পদ্ধতি ও কমপ্লিমেন্ট টুল"
        ctk.CTkLabel(base_card, text=lbl_base_hdr, font=self.fonts["subtitle"], text_color=self.colors["text"]).pack(anchor="w", padx=20, pady=(14, 4))

        self.base_output_lbl = ctk.CTkLabel(
            base_card,
            text="Binary: 0b0 | Octal: 0o0 | Decimal: 0 | Hexadecimal: 0x0 | 1's Comp: 0 | 2's Comp: 0",
            font=self.fonts["mono_bold"],
            text_color=self.colors["accent_primary"],
            justify="left"
        )
        self.base_output_lbl.pack(anchor="w", padx=20, pady=10)

        self.convert_ieee_754()

    def convert_ieee_754(self):
        if not hasattr(self, "ieee_entry") or not self.ieee_entry.winfo_exists():
            return

        try:
            txt = self.ieee_entry.get().strip()
            if not txt:
                return
            val = float(txt)
            packed = struct.pack('>f', val)
            bits_int = struct.unpack('>I', packed)[0]
            bin_32 = f"{bits_int:032b}"

            sign_bit = int(bin_32[0])
            exp_bits = bin_32[1:9]
            biased_exp = int(exp_bits, 2)
            unbiased_exp = biased_exp - 127
            mant_bits = bin_32[9:]
            hex_str = f"0x{bits_int:08X}"

            mant_val = 0.0
            for idx, bit in enumerate(mant_bits):
                if bit == '1':
                    mant_val += 2.0 ** -(idx + 1)

            normalized_significand = 1.0 + mant_val
            reconstructed_val = ((-1) ** sign_bit) * (2.0 ** unbiased_exp) * normalized_significand

            # Fixed Point Binary representation of integer & fraction
            sign_str = "-" if val < 0 else ""
            abs_val = abs(val)
            int_part = int(abs_val)
            frac_part = abs_val - int_part

            int_bin = bin(int_part)[2:]
            frac_bin_list = []
            f_curr = frac_part
            for _ in range(12):
                if f_curr == 0:
                    break
                f_curr *= 2
                b = int(f_curr)
                frac_bin_list.append(str(b))
                f_curr -= b

            frac_bin_str = "".join(frac_bin_list) if frac_bin_list else "0"
            fixed_point_bin = f"{sign_str}{int_bin}.{frac_bin_str}_2"

            # Redraw 32-Bit Color-Coded Bitfield Canvas
            if self.ieee_canvas and self.ieee_canvas.winfo_exists():
                self.ieee_canvas.delete("all")
                cw = max(self.ieee_canvas.winfo_width(), 900)
                bit_w = (cw - 40) / 32.0

                for b_idx in range(32):
                    x1 = 20 + b_idx * bit_w
                    x2 = x1 + bit_w
                    bit_val = bin_32[b_idx]

                    if b_idx == 0:
                        clr = self.colors["error"]
                    elif 1 <= b_idx <= 8:
                        clr = self.colors["accent_secondary"]
                    else:
                        clr = self.colors["accent_primary"]

                    self.ieee_canvas.create_rectangle(x1, 35, x2, 85, fill=clr, outline=self.colors["bg_canvas"], width=1)
                    self.ieee_canvas.create_text((x1 + x2)/2, 60, text=bit_val, fill="#000000" if (clr != self.colors["bg_card"]) else "#FFFFFF", font=self.fonts["mono_bold"])
                    self.ieee_canvas.create_text((x1 + x2)/2, 20, text=str(31 - b_idx), fill=self.colors["text_muted"], font=self.fonts["small"])

                self.ieee_canvas.create_text(25, 105, text=f"Sign (S: 1b) = {sign_bit}", fill=self.colors["error"], font=self.fonts["mono_bold"], anchor="w")
                self.ieee_canvas.create_text(220, 105, text=f"Exponent (E: 8b) = {exp_bits} (Biased: {biased_exp}, Unbiased e: {unbiased_exp})", fill=self.colors["accent_secondary"], font=self.fonts["mono_bold"], anchor="w")
                self.ieee_canvas.create_text(600, 105, text=f"Mantissa (M: 23b) | Hex: {hex_str}", fill=self.colors["accent_primary"], font=self.fonts["mono_bold"], anchor="w")

            # Update Text Breakdown Cards
            sign_meaning = "Negative (-)" if sign_bit == 1 else "Positive (+)"
            scientific_norm = f"(-1)^{sign_bit} × 1.{mant_bits[:6]}..._2 × 2^{unbiased_exp}"

            self.ieee_sign_lbl.configure(text=f"Sign Bit (S, Bit 31): {sign_bit} ➔ {sign_meaning}")
            self.ieee_exp_lbl.configure(text=f"Biased Exponent (E, Bits 30-23): {exp_bits}_2 ➔ Decimal {biased_exp} | Unbiased e = E - 127 = {unbiased_exp}")
            self.ieee_mant_lbl.configure(text=f"Mantissa / Fraction (M, Bits 22-0): {mant_bits}_2 ➔ Fractional Value = {mant_val:.6f}\nNormalized Scientific Notation: {scientific_norm} ➔ Real Value: {reconstructed_val}")

            # Base Conversion for Integer Part & Signed 2's Complement
            int_val = int(val)
            twos_comp_8 = f"{(-int_val) & 0xFF:08b}" if int_val < 0 else f"{int_val & 0xFF:08b}"
            twos_comp_16 = f"{(-int_val) & 0xFFFF:016b}" if int_val < 0 else f"{int_val & 0xFFFF:016b}"

            b_txt = (
                f"Fixed-Point Binary: {fixed_point_bin}\n"
                f"Integer Part Binary: {bin(abs(int_part))}\n"
                f"Hexadecimal (IEEE 32-Bit): {hex_str}\n"
                f"8-Bit Signed 2's Complement: 0b{twos_comp_8}\n"
                f"16-Bit Signed 2's Complement: 0b{twos_comp_16}"
            )
            self.base_output_lbl.configure(text=b_txt)

        except ValueError:
            pass

    # =========================================================================
    # TAB 6: INTERACTIVE STUDENT QUIZ & CHALLENGE MODE
    # =========================================================================
    def build_tab_quiz(self):
        container = ctk.CTkFrame(self.tab_quiz, fg_color="transparent")
        container.pack(fill="both", expand=True)

        score_bar = ctk.CTkFrame(container, fg_color=self.colors["bg_card"], height=65, corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        score_bar.pack(fill="x", pady=(0, 12))
        score_bar.pack_propagate(False)

        score_txt = "Score: 0 / 0 (0%)" if self.current_lang == "EN" else "স্কোর: ০ / ০ (০%)"
        self.quiz_score_lbl = ctk.CTkLabel(score_bar, text=score_txt, font=self.fonts["title"], text_color=self.colors["text"])
        self.quiz_score_lbl.pack(side="left", padx=20)

        streak_txt = "🔥 Current Streak: 0" if self.current_lang == "EN" else "🔥 বর্তমান স্ট্রিক: ০"
        self.quiz_streak_lbl = ctk.CTkLabel(score_bar, text=streak_txt, font=self.fonts["subtitle"], text_color=self.colors["accent_primary"])
        self.quiz_streak_lbl.pack(side="right", padx=20)

        self.quiz_card = ctk.CTkFrame(container, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        self.quiz_card.pack(fill="both", expand=True, pady=5)

        self.quiz_q_text = ctk.CTkLabel(self.quiz_card, text="Question Title", font=self.fonts["title"], text_color=self.colors["text"])
        self.quiz_q_text.pack(pady=(22, 10))

        self.quiz_q_sub = ctk.CTkLabel(self.quiz_card, text="Question Subtitle", font=self.fonts["subtitle"], text_color=self.colors["text_muted"])
        self.quiz_q_sub.pack(pady=(0, 20))

        self.quiz_options_frame = ctk.CTkFrame(self.quiz_card, fg_color="transparent")
        self.quiz_options_frame.pack(fill="both", expand=True, padx=40, pady=10)

        btn_next = "➡️ Next Challenge Question" if self.current_lang == "EN" else "➡️ পরবর্তী কুইজ প্রশ্ন"
        ctk.CTkButton(
            self.quiz_card,
            text=btn_next,
            command=self.generate_new_quiz_question,
            fg_color=self.colors["accent_primary"],
            text_color="#000000" if self.colors["mode"] == "light" else "#0F0B1E",
            font=self.fonts["body_bold"],
            height=42,
            width=260,
            corner_radius=8
        ).pack(pady=22)

        self.generate_new_quiz_question()

    def generate_new_quiz_question(self):
        import random
        if not hasattr(self, "quiz_options_frame") or not self.quiz_options_frame.winfo_exists():
            return

        for widget in self.quiz_options_frame.winfo_children():
            widget.destroy()

        gate = random.choice(self.GATE_TYPES)
        a = random.choice([True, False])
        b = random.choice([True, False])
        correct_output = int(self.evaluate_gate(gate, [a, b]))

        self.current_quiz_question = {
            "gate": gate,
            "A": a,
            "B": b,
            "answer": gate
        }

        q_t = "Challenge: Identify the Logic Gate!" if self.current_lang == "EN" else "চ্যালেঞ্জ: লজিক গেটটি শনাক্ত করুন!"
        q_s = f"Input A = {int(a)}   |   Input B = {int(b)}   --->   Output Y = {correct_output}\nWhich logic gate produces this exact output?" if self.current_lang == "EN" else f"ইনপুট A = {int(a)}   |   ইনপুট B = {int(b)}   --->   আউটপুট Y = {correct_output}\nকোন লজিক গেটের আউটপুট এটি হবে?"

        self.quiz_q_text.configure(text=q_t)
        self.quiz_q_sub.configure(text=q_s)

        choices = [gate]
        while len(choices) < 4:
            g = random.choice(self.GATE_TYPES)
            if g not in choices:
                choices.append(g)
        random.shuffle(choices)

        for i, choice in enumerate(choices):
            r, c = i // 2, i % 2
            btn = ctk.CTkButton(
                self.quiz_options_frame,
                text=choice,
                font=self.fonts["subtitle"],
                fg_color=self.colors["bg_dark"],
                hover_color=self.colors["accent_secondary"],
                height=70,
                corner_radius=10,
                command=lambda opt=choice: self.check_quiz_answer(opt)
            )
            btn.grid(row=r, column=c, padx=15, pady=15, sticky="nsew")

        self.quiz_options_frame.grid_columnconfigure(0, weight=1)
        self.quiz_options_frame.grid_columnconfigure(1, weight=1)

    def check_quiz_answer(self, selected_opt):
        correct = self.current_quiz_question["answer"]
        self.quiz_total += 1

        if selected_opt == correct:
            self.quiz_score += 1
            self.quiz_streak += 1
            msg_t = "🎉 Correct!" if self.current_lang == "EN" else "🎉 সঠিক উত্তর!"
            msg_b = f"Awesome! The gate is indeed {correct}." if self.current_lang == "EN" else f"সাবাশ! লজিক গেটটি আসলেই {correct}।"
            messagebox.showinfo(msg_t, msg_b)
        else:
            self.quiz_streak = 0
            msg_t = "❌ Incorrect" if self.current_lang == "EN" else "❌ ভুল উত্তর"
            msg_b = f"Oops! You chose {selected_opt}.\nThe correct gate was {correct}." if self.current_lang == "EN" else f"উফ! আপনি {selected_opt} বেছে নিয়েছেন।\nসঠিক উত্তর ছিল {correct}।"
            messagebox.showerror(msg_t, msg_b)

        acc = (self.quiz_score / self.quiz_total) * 100
        lbl_s = f"Score: {self.quiz_score} / {self.quiz_total} ({acc:.1f}%)" if self.current_lang == "EN" else f"স্কোর: {self.quiz_score} / {self.quiz_total} ({acc:.1f}%)"
        lbl_str = f"🔥 Current Streak: {self.quiz_streak}" if self.current_lang == "EN" else "🔥 বর্তমান স্ট্রিক: ০"

        self.quiz_score_lbl.configure(text=lbl_s)
        self.quiz_streak_lbl.configure(text=lbl_str)

        self.generate_new_quiz_question()

    # =========================================================================
    # TAB 7: EXHAUSTIVE 10-CATEGORY BILINGUAL SUPER CHEAT SHEET
    # =========================================================================
    def build_tab_reference(self):
        container = ctk.CTkFrame(self.tab_ref, fg_color="transparent")
        container.pack(fill="both", expand=True)

        left_col = ctk.CTkFrame(container, width=340, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        left_col.pack(side="left", fill="y", padx=(0, 12), pady=5)
        left_col.pack_propagate(False)

        lbl_topic = "📚 Select Cheat Sheet Topic" if self.current_lang == "EN" else "📚 চিট শিটের বিষয় বাছুন"
        ctk.CTkLabel(left_col, text=lbl_topic, font=self.fonts["subtitle"], text_color=self.colors["text"]).pack(pady=(18, 10))

        categories = [
            "🟢 1. Basic Logic Gates (মৌলিক গেট)",
            "🔵 2. Universal Logic Gates (সার্বজনীন গেট)",
            "🟣 3. Combinational Circuits (কম্বিনেশনাল সার্কিট)",
            "🔴 4. Sequential Logic & Flip-Flops (ফ্লিপ-ফ্লপ)",
            "🟡 5. Counters & Registers (কাউন্টার ও রেজিস্টার)",
            "🟠 6. Boolean Algebra Theorems (উপপাদ্য)",
            "⚙️ 7. K-Map & Logic Minimization (কে-ম্যাপ)",
            "🔌 8. IC Chips & Pinouts (৭৪০০ আইসি পিনআউট)",
            "💻 9. Microprocessors & ALU (সিপিইউ গঠন)",
            "🔢 10. Binary Math & Numbers (বাইনারি গণিত)"
        ]

        self.cheat_category_var = tk.StringVar(value=categories[0])

        cat_dropdown = ctk.CTkOptionMenu(
            left_col,
            values=categories,
            variable=self.cheat_category_var,
            command=self.on_cheat_category_changed,
            width=290,
            height=36,
            corner_radius=8,
            fg_color=self.colors["bg_dark"],
            button_color=self.colors["accent_primary"],
            button_hover_color=self.colors["accent_hover"],
            text_color=self.colors["text"]
        )
        cat_dropdown.pack(pady=10, padx=15)

        lbl_theme = "🎨 App Theme Selector" if self.current_lang == "EN" else "🎨 অ্যাপ থিম সিলেক্টর"
        ctk.CTkLabel(left_col, text=lbl_theme, font=self.fonts["subtitle"], text_color=self.colors["text"]).pack(pady=(20, 6))

        theme_dropdown = ctk.CTkOptionMenu(
            left_col,
            values=list(self.THEMES.keys()),
            command=self.change_app_theme,
            width=290,
            height=36,
            corner_radius=8,
            fg_color=self.colors["bg_dark"],
            button_color=self.colors["accent_primary"],
            button_hover_color=self.colors["accent_hover"],
            text_color=self.colors["text"]
        )
        theme_dropdown.set(self.current_theme_name)
        theme_dropdown.pack(pady=6, padx=15)

        lbl_exp = "📷 Export Visual Canvas" if self.current_lang == "EN" else "📷 ক্যানভাস এক্সপোর্ট"
        ctk.CTkLabel(left_col, text=lbl_exp, font=self.fonts["subtitle"], text_color=self.colors["text"]).pack(pady=(20, 6))

        lbl_btn_exp = "🖼️ Save Canvas Image (PNG)" if self.current_lang == "EN" else "🖼️ ক্যানভাস সেভ করুন (PNG)"
        ctk.CTkButton(
            left_col,
            text=lbl_btn_exp,
            command=self.export_canvas_image,
            fg_color=self.colors["accent_primary"],
            text_color="#000000" if self.colors["mode"] == "light" else "#0F0B1E",
            font=self.fonts["body_bold"],
            height=38,
            width=290,
            corner_radius=8
        ).pack(pady=6, padx=15)

        right_col = ctk.CTkFrame(container, fg_color=self.colors["bg_card"], corner_radius=14, border_width=1, border_color=self.colors["card_border"])
        right_col.pack(side="right", fill="both", expand=True, pady=5)

        self.cheat_title_label = ctk.CTkLabel(right_col, text="🟢 1. Basic Logic Gates", font=self.fonts["title"], text_color=self.colors["text"])
        self.cheat_title_label.pack(pady=15)

        self.ref_scroll = ctk.CTkScrollableFrame(right_col, fg_color=self.colors["bg_canvas"], corner_radius=10)
        self.ref_scroll.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        self.populate_cheat_sheet_content()

    def on_cheat_category_changed(self, choice):
        self.cheat_category_var.set(choice)
        self.populate_cheat_sheet_content()

    def populate_cheat_sheet_content(self):
        if not hasattr(self, "ref_scroll") or not self.ref_scroll.winfo_exists():
            return

        for widget in self.ref_scroll.winfo_children():
            widget.destroy()

        cat = self.cheat_category_var.get()
        self.cheat_title_label.configure(text=cat)

        cards_data = []

        if "1. Basic Logic Gates" in cat:
            if self.current_lang == "EN":
                cards_data = [
                    ("AND Gate (The Bank Vault)", "Formula: Y = A • B", "🔒 Real-Life Story: Bank vault with 2 key locks. BOTH keys (A AND B) must be turned ON for the door to open! If 1 key is 0, vault stays locked (0).", "Academic Rule: Output is 1 ONLY if ALL inputs are 1."),
                    ("OR Gate (The Bedroom Lights)", "Formula: Y = A + B", "💡 Real-Life Story: Bedroom light with 2 switches. Turning ON Switch A OR Switch B (or both!) lights up the room (1). Off (0) only if BOTH are off!", "Academic Rule: Output is 1 if AT LEAST ONE input is 1."),
                    ("NOT Gate (The Opposite Machine)", "Formula: Y = ¬A", "🙃 Real-Life Story: A silly robot who always says the opposite! Say YES (1), it outputs NO (0). Say NO (0), it outputs YES (1).", "Academic Rule: Inverts the single input signal."),
                    ("NAND Gate (The Burglar Alarm)", "Formula: Y = ¬(A • B)", "🚨 Real-Life Story: Burglar alarm stays ON (1) peacefully until both security sensors detect a burglar (1 AND 1), tripping the system to 0!", "Academic Rule: Universal Gate. Opposite of AND gate."),
                    ("NOR Gate (The Quiet Library)", "Formula: Y = ¬(A + B)", "🤫 Real-Life Story: Library quiet sign stays ON (1) only when EVERYONE is quiet (0 AND 0). If Student A or B speaks (1), light turns OFF (0)!", "Academic Rule: Universal Gate. Opposite of OR gate."),
                    ("XOR Gate (The Ice Cream Choice)", "Formula: Y = A ⊕ B", "🍦 Real-Life Story: You can have Chocolate OR Vanilla ice cream, but NOT BOTH! Output is 1 when inputs are DIFFERENT.", "Academic Rule: Output is 1 if inputs are DIFFERENT (Odd parity)."),
                    ("XNOR Gate (The Twin Detector)", "Formula: Y = ¬(A ⊕ B)", "👯 Real-Life Story: Referee checking matching shoes! If both wear 0s or both wear 1s, it screams MATCH (1)! If different, outputs 0.", "Academic Rule: Output is 1 if inputs are EXACT MATCHES (Even parity).")
                ]
            else:
                cards_data = [
                    ("অ্যান্ড গেট (AND Gate)", "সূত্র: Y = A • B", "🔒 ব্যাংক ভল্ট গল্প: ব্যাংক ভল্টে ২টি লক। চাবি A এবং B ২টিই অন (১ এবং ১) হলে তবেই ভল্ট খুলবে (১)। যেকোনো ১টি চাবি না থাকলে ভল্ট বন্ধ (০)।", "একাডেমিক নিয়ম: সব ইনপুট ১ হলেই কেবল আউটপুট ১ হবে।"),
                    ("অর গেট (OR Gate)", "সূত্র: Y = A + B", "💡 ঘরের লাইট গল্প: ঘরে ২টি সুইচ। যেকোনো ১টি সুইচ অন করলেই (A অথবা B) লাইট জ্বলবে (১)। ২টি অফ থাকলেই কেবল ঘর অন্ধকার (০)।", "একাডেমিক নিয়ম: কমপক্ষে ১টি ইনপুট ১ হলেই আউটপুট ১ হবে।"),
                    ("নট গেট (NOT Gate)", "সূত্র: Y = ¬A", "🙃 উল্টো কথা বলা রোবট: যা বলবেন তার উল্টো করবে! আপনি হ্যা (১) বললে সে না (০) বলবে, না (০) বললে হ্যা (১) বলবে।", "একাডেমিক নিয়ম: ইনপুট সিগন্যালকে সম্পূর্ণ উল্টে দেয়।"),
                    ("ন্যান্ড গেট (NAND Gate)", "সূত্র: Y = ¬(A • B)", "🚨 সিকিউরিটি অ্যালার্ম: শান্তভাবে ১ থাকে, কেবল ২টি সেন্সরই চোর শনাক্ত করলে (১ ও ১) অ্যালার্ম বাজিয়ে ০ হয়!", "একাডেমিক নিয়ম: সার্বজনীন গেট। অ্যান্ড গেটের বিপরীত।"),
                    ("নর গেট (NOR Gate)", "সূত্র: Y = ¬(A + B)", "🤫 নিরব লাইব্রেরি: সবাই চুপ (০ ও ০) থাকলে সংকেত ১। ছাত্র A বা B কথা বললেই সংকেত ০ হয়ে যায়!", "একাডেমিক নিয়ম: সার্বজনীন গেট। অর গেটের বিপরীত।"),
                    ("এক্স-অর গেট (XOR Gate)", "সূত্র: Y = A ⊕ B", "🍦 আইসক্রিম চয়েস: ২টি ইনপুট ভিন্ন হলে (০-১ বা ১-০) আউটপুট ১, কিন্তু মিল থাকলে (০-০ বা ১-১) আউটপুট ০।", "একাডেমিক নিয়ম: ইনপুট ২টি ভিন্ন হলেই কেবল আউটপুট ১ হয়।"),
                    ("এক্স-নর গেট (XNOR Gate)", "সূত্র: Y = ¬(A ⊕ B)", "👯 জমজ মিল নির্দেশক: ২টি ইনপুটই যদি ০ হয় বা ২টিই যদি ১ হয় (হুবহু মিল), তবে আউটপুট ১। অমিল হলে ০।", "একাডেমিক নিয়ম: ইনপুট ২টি হুবহু এক হলে আউটপুট ১ হয়।")
                ]

        elif "2. Universal Logic Gates" in cat:
            if self.current_lang == "EN":
                cards_data = [
                    ("What is a Universal Gate?", "Universal: NAND & NOR", "💡 Why they matter: ANY boolean function or computer CPU can be built using solely NAND gates or solely NOR gates! No other gates needed.", "Hardware Fact: CMOS fabrication prefers NAND because it uses fewer transistors and runs faster."),
                    ("Building NOT using NAND", "Y = A NAND A", "💡 Trick: Connect both inputs of a NAND gate together to input A. It becomes a perfect NOT inverter!", "Logic Conversion: ¬(A • A) = ¬A."),
                    ("Building AND using NAND", "Y = (A NAND B) NAND (A NAND B)", "💡 Trick: Pass A & B into a NAND gate, then pass the output through a NAND inverter to flip it back!", "Logic Conversion: ¬(¬(A • B)) = A • B."),
                    ("Building OR using NAND", "Y = (A NAND A) NAND (B NAND B)", "💡 Trick: Invert A with NAND, invert B with NAND, then feed both inverted signals into a third NAND gate!", "De Morgan Proof: ¬(¬A • ¬B) = A + B.")
                ]
            else:
                cards_data = [
                    ("সার্বজনীন গেট কী?", "সার্বজনীন: NAND ও NOR", "💡 গুরুত্ব: কেবল ন্যান্ড গেট বা কেবল নর গেট দিয়ে পুরো কম্পিউটার বা যেকোনো জটিল লজিক সার্কিট বানিয়ে ফেলা যায়!", "হার্ডওয়্যার তথ্য: ন্যান্ড গেটে কম ট্রানজিস্টর লাগে এবং দ্রুত গতিতে কাজ করে।"),
                    ("ন্যান্ড দিয়ে নট গেট (NOT)", "Y = A NAND A", "💡 কৌশল: ন্যান্ড গেটের ২টি ইনপুট একসাথে জুড়ে দিলে এটি পারফেক্ট নট (NOT) গেট হয়ে যায়!", "লজিক রূপান্তর: ¬(A • A) = ¬A।"),
                    ("ন্যান্ড দিয়ে অ্যান্ড গেট (AND)", "Y = (A NAND B) NAND (A NAND B)", "💡 কৌশল: A ও B কে ন্যান্ড গেটে দিয়ে আউটপুটকে পুনরায় ন্যান্ড ইনভার্টার দিয়ে সোজা করে নিন!", "লজিক রূপান্তর: ¬(¬(A • B)) = A • B।"),
                    ("ন্যান্ড দিয়ে অর গেট (OR)", "Y = (A NAND A) NAND (B NAND B)", "💡 কৌশল: A ও B কে আলাদা ন্যান্ড দিয়ে উল্টে তৃতীয় ন্যান্ড গেটে ইনপুট দিন!", "ডি মরগ্যান প্রমাণ: ¬(¬A • ¬B) = A + B।")
                ]

        elif "3. Combinational Circuits" in cat:
            if self.current_lang == "EN":
                cards_data = [
                    ("Half Adder", "Sum = A ⊕ B | Carry = A • B", "💡 Easy Story: Adds 2 single bits. 0+0=0, 0+1=1, 1+0=1, 1+1=10 (Sum=0, Carry=1).", "Building Block: Basic binary addition."),
                    ("Full Adder", "Sum = A ⊕ B ⊕ Cin | Cout = AB + Cin(A⊕B)", "💡 Easy Story: Adds 3 bits together (A + B + Carry In) just like column addition in school math!", "Building Block: Used inside CPU ALUs for multi-bit arithmetic."),
                    ("4-Bit Ripple Carry Adder", "Adds numbers 0 to 15", "💡 Easy Story: Chains 4 Full Adders side-by-side to add 4-bit numbers in nanoseconds!", "Building Block: Multi-bit adder bus architecture."),
                    ("2:1 Multiplexer (MUX)", "Y = I1 if S=1 else I0", "💡 Easy Story: The Railroad Switcher! Select S chooses which input train track passes to output Y.", "Building Block: Data routing and bus selection."),
                    ("2-to-4 Decoder", "Active Line Y = 2*A + B", "💡 Easy Story: The Secret Code Keypad! Type a 2-bit code (00..11) to light up 1 of 4 outputs.", "Building Block: Memory address decoding."),
                    ("SR Latch Memory", "Set: Q=1 | Reset: Q=0", "💡 Easy Story: The Memory Cell! Press Set to remember 1. Remembers even after releasing button!", "Building Block: Basic 1-bit static RAM memory.")
                ]
            else:
                cards_data = [
                    ("হাফ অ্যাডার (Half Adder)", "Sum = A ⊕ B | Carry = A • B", "💡 সহজ গল্প: ২টি ১-বিট যোগ করে। ০+০=০, ০+১=১, ১+০=১, ১+১=১০ (সাম=০, ক্যারি=১)।", "গঠন উপাদান: বাইনারি যোগের মূল উপাদান।"),
                    ("ফুল অ্যাডার (Full Adder)", "Sum = A ⊕ B ⊕ Cin | Cout = AB + Cin(A⊕B)", "💡 সহজ গল্প: ৩টি বিট যোগ করে (A + B + আগের কলামের ক্যারি)। ঠিক স্কুলের কলাম যোগের মতো!", "গঠন উপাদান: সিপিইউ এএলইউ (ALU) তে ব্যবহৃত হয়।"),
                    ("৪-বিট রিপল ক্যারি অ্যাডার", "১৫ + ১৫ = ৩০ পর্যন্ত যোগ", "💡 সহজ গল্প: ৪টি ফুল অ্যাডার পাশাপাশি যুক্ত করে ৪-বিটের বাইনারি যোগ মুহূর্তেই করা হয়!", "গঠন উপাদান: মাল্টি-বিট অ্যাডার বাস।"),
                    ("২:১ মাল্টিপ্লেক্সার (MUX)", "Y = I1 (যদি S=১) নতুবা I0", "💡 সহজ গল্প: রেললাইন সুইচার! সিলেক্ট সুইচ S ঠিক করে ইনপুট লাইনের কোনটি আউটপুটে যাবে।", "গঠন উপাদান: ডাটা রাউটিং ও বাস সিলেকশন।"),
                    ("২-টু-৪ ডিকডার (Decoder)", "সক্রিয় লাইন Y = 2*A + B", "💡 সহজ গল্প: গোপন কোড কিপ্যাড! ২-বিটের কোড দিলে ৪টি আউটপুটের ঠিক ১টি লাইট জ্বলে ওঠে।", "গঠন উপাদান: মেমোরি অ্যাড্রেস ডিকোডিং।"),
                    ("এসআর ল্যাচ (SR Latch)", "Set: Q=১ | Reset: Q=০", "💡 সহজ গল্প: মেমোরি সেল! সেট চাপলে ১ মেমোরিতে জমা থাকে বোতাম ছেড়ে দিলেও!", "গঠন উপাদান: ১-বিট র‍্যাম (RAM) মেমোরি।")
                ]

        elif "4. Sequential Logic" in cat:
            if self.current_lang == "EN":
                cards_data = [
                    ("Latch vs Flip-Flop", "Level vs Edge Triggered", "💡 Key Difference: Latches change output anytime input changes (Level Sensitive). Flip-Flops change ONLY on clock pulse ticks (Edge Sensitive)!", "Memory Rule: Flip-Flops synchronize computer memory with system clock."),
                    ("D Flip-Flop (Data Latch)", "Q(t+1) = D", "💡 Concept: Whatever is on input D gets captured and frozen into memory when the clock ticks!", "Memory Rule: Standard building block for CPU registers."),
                    ("JK Flip-Flop (Universal)", "J=1,K=1 -> Toggle Q", "💡 Concept: Fixes the invalid state of SR latch! When J=1 and K=1, it toggles memory back and forth (1->0->1).", "Memory Rule: Universal flip-flop for counters."),
                    ("T Flip-Flop (Toggle)", "T=1 -> Invert Memory", "💡 Concept: Like a light switch push-button! Pressing button (T=1) flips state between ON and OFF.", "Memory Rule: Used in digital counters and frequency dividers.")
                ]
            else:
                cards_data = [
                    ("ল্যাচ বনাম ফ্লিপ-ফ্লপ", "লেভেল বনাম এজ ট্রিগার্ড", "💡 মূল পার্থক্য: ল্যাচ ইনপুট বদলালেই সাথে সাথে বদলায়। ফ্লিপ-ফ্লপ কেবল ক্লক পালসের টিকে (Edge) বদলায়!", "মেমোরি নিয়ম: ফ্লিপ-ফ্লপ কম্পিউটারের মেমোরিকে সিস্টেম ক্লকের সাথে সিঙ্ক করে।"),
                    ("ডি ফ্লিপ-ফ্লপ (D Flip-Flop)", "Q(t+1) = D", "💡 ধারণা: ক্লক টিক করার সাথে সাথে ইনপুট D এর মান মেমোরিতে সেভ হয়ে জমে যায়!", "মেমোরি নিয়ম: সিপিইউ রেজিস্টারের মূল উপাদান।"),
                    ("জে-কে ফ্লিপ-ফ্লপ (JK Flip-Flop)", "J=১,K=১ -> টগল (Toggle)", "💡 ধারণা: এসআর ল্যাচের সমস্যা সমাধান করে! J=১ ও K=১ হলে মেমোরি মান ১->০->১ টগল করতে থাকে।", "মেমোরি নিয়ম: কাউন্টার তৈরির জন্য সার্বজনীন ফ্লিপ-ফ্লপ।"),
                    ("টি ফ্লিপ-ফ্লপ (T Flip-Flop)", "T=১ -> মেমোরি উল্টে দেওয়া", "💡 ধারণা: পুশ-বাটন লাইট সুইচের মতো! বাটন চাপলে (T=১) অন ও অফের মধ্যে স্টেট বদলায়।", "মেমোরি নিয়ম: ডিজিটাল কাউন্টারে ব্যবহৃত হয়।")
                ]

        elif "5. Counters & Registers" in cat:
            if self.current_lang == "EN":
                cards_data = [
                    ("Shift Registers (SIPO, PISO)", "Serial vs Parallel", "💡 Concept: Passes bits step-by-step down a line of flip-flops like a bucket-brigade water line!", "Hardware Role: Used in USB cables to convert serial data to parallel memory."),
                    ("Ripple Counter (Asynchronous)", "Clock ripples down chain", "💡 Concept: Output of Flip-Flop 0 triggers Flip-Flop 1, which triggers Flip-Flop 2. Counts 0, 1, 2, 3...!", "Hardware Role: Simple digital clock timers."),
                    ("Synchronous Counter", "Shared global clock pulse", "💡 Concept: ALL flip-flops receive the clock pulse at the exact same instant for ultra-high speed counting!", "Hardware Role: High-speed CPU clock division.")
                ]
            else:
                cards_data = [
                    ("শিফট রেজিস্টার (Shift Register)", "সিরিয়াল ও প্যারালাল ডাটা", "💡 ধারণা: বালতি লাইনের মতো ১টি ফ্লিপ-ফ্লপ থেকে আরেকটিতে বিট ১টি ১টি করে পাস করে!", "হার্ডওয়্যার ভূমিকা: ইউএসবি (USB) ক্যাবলে ডাটা আদান-প্রদানে ব্যবহৃত হয়।"),
                    ("রিপল কাউন্টার (Ripple Counter)", "অ্যাসিঙ্কোনাস গণনাকারী", "💡 ধারণা: প্রথম ফ্লিপ-ফ্লপের আউটপুট দ্বিতীয়টিকে ট্রিগার করে। এভাবে ০, ১, ২, ৩... গণনা করে!", "হার্ডওয়্যার ভূমিকা: ডিজিটাল ঘড়ির টাইমার।"),
                    ("সিনক্রোনাস কাউন্টার", "একসাথে ক্লক পালস", "💡 ধারণা: সব ফ্লিপ-ফ্লপ একই সাথে ক্লক সিগন্যাল পায়, ফলে অত্যন্ত দ্রুত গণনা করতে পারে!", "হার্ডওয়্যার ভূমিকা: সিপিইউ ফ্রিকোয়েন্সি বিভাজন।")
                ]

        elif "6. Boolean Algebra Theorems" in cat:
            if self.current_lang == "EN":
                cards_data = [
                    ("Identity Laws", "A • 1 = A | A + 0 = A", "💡 Trick: ANDing with 1 or ORing with 0 preserves original value.", "Theorem"),
                    ("Null / Domination Laws", "A • 0 = 0 | A + 1 = 1", "💡 Trick: 0 dominates AND; 1 dominates OR.", "Theorem"),
                    ("Idempotent Laws", "A • A = A | A + A = A", "💡 Trick: Duplicate variables are redundant.", "Theorem"),
                    ("Complement Laws", "A • ¬A = 0 | A + ¬A = 1", "💡 Trick: Signal and inverse product is 0, sum is 1.", "Theorem"),
                    ("Double Negation Law", "¬(¬A) = A", "💡 Trick: Two NOTs cancel out.", "Theorem"),
                    ("De Morgan's Laws", "¬(A•B) = ¬A + ¬B | ¬(A+B) = ¬A • ¬B", "💡 Trick: Break the bar, change the sign!", "Theorem"),
                    ("Absorption Laws", "A + (A • B) = A | A • (A + B) = A", "💡 Trick: Absorbs redundant terms inside parenthesis.", "Theorem")
                ]
            else:
                cards_data = [
                    ("আইডেন্টিটি উপপাদ্য (Identity)", "A • ১ = A | A + ০ = A", "💡 কৌশল: ১ দিয়ে অ্যান্ড বা ০ দিয়ে অর করলে মূল মান অপরিবর্তিত থাকে।", "উপপাদ্য"),
                    ("নাল উপপাদ্য (Null Laws)", "A • ০ = ০ | A + ১ = ১", "💡 কৌশল: ০ দিয়ে অ্যান্ড করলে ফল ০; ১ দিয়ে অর করলে ফল ১।", "উপপাদ্য"),
                    ("আইডেমপোটেন্ট আইন (Idempotent)", "A • A = A | A + A = A", "💡 কৌশল: একই ভেরিয়েবল একাধিকবার গুণ বা যোগ করলে মান একটাই থাকে।", "উপপাদ্য"),
                    ("পরিপূরক আইন (Complement)", "A • ¬A = ০ | A + ¬A = ১", "💡 কৌশল: সংকেত ও তার উল্টোর গুণফল ০, যোগফল ১।", "উপপাদ্য"),
                    ("দ্বিগুণ বিপরীত আইন", "¬(¬A) = A", "💡 কৌশল: ২টি নট (NOT) পরস্পর বাতিল হয়ে যায়।", "উপপাদ্য"),
                    ("ডি মরগ্যানের সূত্র (De Morgan)", "¬(A•B) = ¬A + ¬B | ¬(A+B) = ¬A • ¬B", "💡 কৌশল: বার ভাঙো, চিহ্ন বদলাও!", "উপপাদ্য"),
                    ("শোষণ আইন (Absorption Laws)", "A + (A • B) = A | A • (A + B) = A", "💡 কৌশল: ব্র্যাকেটের ভিতরের অতিরিক্ত পদ মুছে যায়।", "উপপাদ্য")
                ]

        elif "7. K-Map & Logic Minimization" in cat:
            if self.current_lang == "EN":
                cards_data = [
                    ("What is a K-Map?", "Graphical Simplification Grid", "💡 Concept: A grid technique that groups adjacent 1s to simplify complex logic equations without algebra!", "Minimization Rule: Groups must be powers of 2 (1, 2, 4, 8, 16 cells)."),
                    ("Gray Code Headers", "Sequence: 00, 01, 11, 10", "💡 Concept: Columns change by ONLY 1 bit at a time so adjacent cells differ by a single variable!", "Minimization Rule: Essential for visual grouping."),
                    ("SOP vs POS", "Sum of Products vs Product of Sums", "💡 Concept: SOP groups 1s and joins minterms with OR (+). POS groups 0s and joins maxterms with AND (•).", "Minimization Rule: SOP is standard for microchip design.")
                ]
            else:
                cards_data = [
                    ("কার্নফ ম্যাপ (K-Map) কী?", "চিত্রের সাহায্যে বীজগণিত সরলীকরণ", "💡 ধারণা: গ্রিডের ঘরের ১গুলোকে জোড়া বানিয়ে জটিল সমীকরণকে বীজগণিত ছাড়াই অতি সহজে ছোট করার টেকনিক!", "সরলীকরণ নিয়ম: গ্রুপের ঘর সংখ্যা অবশ্যই ২ এর পাওয়ার (১, ২, ৪, ৮, ১৬) হতে হবে।"),
                    ("গ্রে কোড হেডার (Gray Code)", "ক্রম: ০০, ০১, ১১, ১০", "💡 ধারণা: কলামের মান প্রতি ধাপে কেবল ১-বিট বদলায় যাতে পাশের ঘরের সাথে ১টি ভেরিয়েবলেরই তফাত থাকে!", "সরলীকরণ নিয়ম: ভিজ্যুয়াল গ্রুপিংয়ের জন্য আবশ্যক।"),
                    ("SOP বনাম POS", "সাম অব প্রোডাক্টস বনাম প্রোডাক্ট অব সামস", "💡 ধারণা: SOP তে ১গুলোকে গ্রুপিং করা হয় (+) দিয়ে। POS এ ০গুলোকে গুণ (•) দিয়ে যুক্ত করা হয়।", "সরলীকরণ নিয়ম: মাইক্রোচিপ ডিজাইনে SOP স্ট্যান্ডার্ড।")
                ]

        elif "8. IC Chips & Pinouts" in cat:
            if self.current_lang == "EN":
                cards_data = [
                    ("7400 IC (Quad NAND)", "14-Pin DIP Package", "💡 Pinout: 4 independent 2-input NAND gates inside. Pin 14 = VCC (+5V), Pin 7 = GND (0V).", "Hardware Spec"),
                    ("7402 IC (Quad NOR)", "14-Pin DIP Package", "💡 Pinout: 4 independent 2-input NOR gates inside.", "Hardware Spec"),
                    ("7404 IC (Hex Inverter)", "14-Pin DIP Package", "💡 Pinout: 6 independent NOT inverter gates inside.", "Hardware Spec"),
                    ("7408 IC (Quad AND)", "14-Pin DIP Package", "💡 Pinout: 4 independent 2-input AND gates inside.", "Hardware Spec"),
                    ("7432 IC (Quad OR)", "14-Pin DIP Package", "💡 Pinout: 4 independent 2-input OR gates inside.", "Hardware Spec"),
                    ("7486 IC (Quad XOR)", "14-Pin DIP Package", "💡 Pinout: 4 independent 2-input XOR gates inside.", "Hardware Spec")
                ]
            else:
                cards_data = [
                    ("৭৪০০ আইসি (Quad NAND)", "১৪-পিন ডিপ প্যাকেজ", "💡 পিনআউট: ভিতরে ৪টি স্বাধীন ২-ইনপুট ন্যান্ড গেট। পিন ১৪ = VCC (+5V), পিন ৭ = GND (0V)।", "হার্ডওয়্যার স্পেক"),
                    ("৭৪০২ আইসি (Quad NOR)", "১৪-পিন ডিপ প্যাকেজ", "💡 পিনআউট: ভিতরে ৪টি স্বাধীন ২-ইনপুট নর গেট।", "হার্ডওয়্যার স্পেক"),
                    ("৭৪০৪ আইসি (Hex Inverter)", "১৪-পিন ডিপ প্যাকেজ", "💡 পিনআউট: ভিতরে ৬টি স্বাধীন নট (NOT) ইনভার্টার গেট।", "হার্ডওয়্যার স্পেক"),
                    ("৭৪০৮ আইসি (Quad AND)", "১৪-পিন ডিপ প্যাকেজ", "💡 পিনআউট: ভিতরে ৪টি স্বাধীন ২-ইনপুট অ্যান্ড গেট।", "হার্ডওয়্যার স্পেক"),
                    ("৭৪৩২ আইসি (Quad OR)", "১৪-পিন ডিপ প্যাকেজ", "💡 পিনআউট: ভিতরে ৪টি স্বাধীন ২-ইনপুট অর গেট।", "হার্ডওয়্যার স্পেক"),
                    ("৭৪৮৬ আইসি (Quad XOR)", "১৪-পিন ডিপ প্যাকেজ", "💡 পিনআউট: ভিতরে ৪টি স্বাধীন ২-ইনপুট এক্স-অর গেট।", "হার্ডওয়্যার স্পেক")
                ]

        elif "9. Microprocessors & ALU" in cat:
            if self.current_lang == "EN":
                cards_data = [
                    ("Arithmetic Logic Unit (ALU)", "CPU Math Engine", "💡 Concept: The central math engine of the CPU! Executes addition, subtraction, AND, OR, XOR operations.", "CPU Architecture"),
                    ("Program Counter (PC)", "Instruction Memory Pointer", "💡 Concept: Keeps track of the memory address of the VERY NEXT instruction to execute in a program!", "CPU Architecture"),
                    ("Accumulator Register", "Temporary Result Register", "💡 Concept: Holds the immediate intermediate output of ALU calculations before writing back to RAM.", "CPU Architecture")
                ]
            else:
                cards_data = [
                    ("এএলইউ (ALU - Arithmetic Logic Unit)", "সিপিইউ এর গণিত ইঞ্জিন", "💡 ধারণা: কম্পিউটারের মূল অংক করার ইঞ্জিন! এটি যোগ, বিয়োগ, অ্যান্ড, অর, এক্স-অর হিসাব সম্পন্ন করে।", "সিপিইউ গঠন"),
                    ("প্রোগ্রাম কাউন্টার (PC)", "ইনস্ট্রাকশন মেমোরি পয়েন্টার", "💡 ধারণা: প্রোগ্রামের পরবর্তী কোন ইনস্ট্রাকশন বা কমান্ড এক্সিকিউট হবে তার মেমোরি অ্যাড্রেস ধরে রাখে!", "সিপিইউ গঠন"),
                    ("অ্যাকিউমুলেটর (Accumulator)", "অস্থায়ী ফলাফল রেজিস্টার", "💡 ধারণা: র‍্যামে (RAM) সেভ করার আগে এএলইউ (ALU) এর গণনার তাৎক্ষণিক ফলাফল ধরে রাখে।", "সিপিইউ গঠন")
                ]

        else: # Binary Math
            if self.current_lang == "EN":
                cards_data = [
                    ("What is a Bit & Byte?", "1 Byte = 8 Bits", "💡 Story: 1 Bit is 0 or 1. A Byte is 8 bits (like 01001001) storing 1 character.", "Binary Facts"),
                    ("Binary Addition Rules", "0+0=0, 0+1=1, 1+1=10", "💡 Story: 1+1 = 10 in binary (0 sum, 1 carry). 1+1+1 = 11 (1 sum, 1 carry).", "Binary Facts"),
                    ("2's Complement Negative Numbers", "Invert bits + 1", "💡 Story: How computers represent negative numbers! Invert all bits (0->1, 1->0) and add 1.", "Binary Facts"),
                    ("Hexadecimal System (Base-16)", "0-9 and A-F", "💡 Story: Shorthand binary notation. 4 binary bits convert into 1 hex digit (e.g., 1111 = F).", "Binary Facts")
                ]
            else:
                cards_data = [
                    ("বিট ও বাইট কী?", "১ বাইট = ৮ বিট", "💡 গল্প: ১ বিট মানে ০ বা ১। ৮টি বিট মিলে ১ বাইট হয় (যেমন 01001001), যা ১টি অক্ষর প্রকাশ করে।", "বাইনারি তথ্য"),
                    ("বাইনারি যোগের নিয়ম", "০+০=০, ০+১=১, ১+১=১০", "💡 গল্প: বাইনারিতে ১+১=১০ (০ লিখে ১ ক্যারি)। ১+১+১=১১ (১ লিখে ১ ক্যারি)।", "বাইনারি তথ্য"),
                    ("টু'স কমপ্লiment (2's Complement)", "ঋণাত্মক সংখ্যা প্রকাশ", "💡 গল্প: কম্পিউটার যেভাবে বিয়োগ বা নেগেটিভ সংখ্যা প্রকাশ করে! সব বিট উল্টে ১ যোগ করতে হয়।", "বাইনারি তথ্য"),
                    ("হেক্সাডেসিমেল পদ্ধতি (Base-16)", "digits: ০-৯ এবং A-F", "💡 গল্প: বড় বাইনারি সংকেত সহজে লেখার উপায়। ৪টি বাইনারি বিট মিলে ১টি হেক্সা ডিজিট হয় (যেমন 1111 = F)।", "বাইনারি তথ্য")
                ]

        for title_str, formula_str, kid_story, tech_rule in cards_data:
            card = ctk.CTkFrame(self.ref_scroll, fg_color=self.colors["bg_dark"], corner_radius=10, border_width=1, border_color=self.colors["card_border"])
            card.pack(fill="x", pady=8, padx=5)

            ctk.CTkLabel(card, text=title_str, font=self.fonts["subtitle"], text_color=self.colors["accent_primary"]).pack(anchor="w", padx=15, pady=(10, 2))
            ctk.CTkLabel(card, text=formula_str, font=self.fonts["mono_bold"], text_color=self.colors["text"]).pack(anchor="w", padx=15, pady=2)
            ctk.CTkLabel(card, text=kid_story, font=self.fonts["body"], text_color=self.colors["text_secondary"], justify="left", wraplength=700).pack(anchor="w", padx=15, pady=(4, 2))
            ctk.CTkLabel(card, text=tech_rule, font=self.fonts["small"], text_color=self.colors["text_muted"]).pack(anchor="w", padx=15, pady=(2, 10))

    def change_app_theme(self, new_theme_name):
        self.current_theme_name = new_theme_name
        self.colors = self.THEMES[new_theme_name]
        self._apply_ctk_theme()

        self.setup_fonts()

        # Stop active timers before destroying UI
        if self.auto_clock_running and self.auto_clock_job:
            self.root.after_cancel(self.auto_clock_job)
            self.auto_clock_running = False
        if self.cpu_auto_running and self.cpu_auto_job:
            self.root.after_cancel(self.cpu_auto_job)
            self.cpu_auto_running = False

        for widget in self.root.winfo_children():
            widget.destroy()
            
        self.create_main_layout()
        msg = f"Successfully switched theme to '{new_theme_name}'!" if self.current_lang == "EN" else f"অ্যাপ থিম সফলভাবে বদলানো হয়েছে: '{new_theme_name}'!"
        messagebox.showinfo("Theme Changed", msg)

    def export_canvas_image(self):
        filepath = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png"), ("PostScript", "*.ps")],
            title="Export Canvas Visual Diagram"
        )
        if not filepath:
            return

        if filepath.endswith(".ps"):
            self.single_canvas.postscript(file=filepath, colormode="color")
            messagebox.showinfo("Success", f"Canvas exported as PostScript file:\n{filepath}")
        elif PIL_AVAILABLE:
            x = self.single_canvas.winfo_rootx()
            y = self.single_canvas.winfo_rooty()
            w = self.single_canvas.winfo_width()
            h = self.single_canvas.winfo_height()
            img = ImageGrab.grab(bbox=(x, y, x + w, y + h))
            img.save(filepath)
            messagebox.showinfo("Success", f"Canvas exported as PNG image:\n{filepath}")
        else:
            self.single_canvas.postscript(file=filepath + ".ps", colormode="color")
            messagebox.showwarning("PIL Missing", f"PIL package not found. Saved as PostScript (.ps) file instead:\n{filepath}.ps")

    def reset_all_simulations(self):
        self.single_gate_var.set("AND")
        self.single_num_inputs.set(2)
        for v in self.single_input_vars:
            v.set(False)
        for k in self.ic_switches:
            self.ic_switches[k].set(False)
        self.update_single_inputs_ui()
        self.clear_timing_history()
        self.reset_cpu_architecture()
        msg = "All gate inputs, circuits, CPU registers, and timing history have been reset!" if self.current_lang == "EN" else "সব সিমুলেশন ইনপুট, প্রসেসর ও হিস্ট্রি রিসেট করা হয়েছে!"
        messagebox.showinfo("Reset Complete", msg)

    def _setup_shortcuts(self):
        self.root.bind("<Control-r>", lambda e: self.reset_all_simulations())
        self.root.bind("<Escape>", lambda e: self.root.quit())


def evaluate_gate_native_direct(gate_type, inputs):
    return gateflow_engine_bridge.evaluate_gate_native(gate_type, inputs)


if __name__ == "__main__":
    root = tk.Tk()
    app = GateFlowApp(root)
    root.mainloop()
