# ⚡ GateFlow 2.0 Ultimate: Digital Logic & Computer Architecture Suite

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![GUI Framework](https://img.shields.io/badge/GUI-CustomTkinter-brightgreen.svg)](https://github.com/TomSchimansky/CustomTkinter)
[![License](https://img.shields.io/badge/license-MIT-orange.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)]()

> **GateFlow 2.0** is an academic-grade, bilingual (English & Bangla) interactive simulator and CAD suite designed for **Digital Logic Design (DLD)** and **Computer Architecture (COA)** university courses. It combines real-time logic gate simulation, Quine-McCluskey Karnaugh Map reduction, 7400-series DIP IC breadboard visualization, 8-Bit SAP-1 CPU architecture data bus execution, FSM state graphs, and 32-bit IEEE 754 floating-point analysis.

---

## 🌟 Key Modules & Feature Summary

### 1. 🔀 Single Gate Simulator & CMOS Transistor Metrics (Tab 1)
- Interactive 1 to 4 input logic gate simulation (`AND`, `OR`, `NOT`, `NAND`, `NOR`, `XOR`, `XNOR`).
- Real-time 3D LED node glowing signals, particle animations, and active wire voltage highlights (+5.0V HIGH / 0.0V LOW).
- Dynamic CMOS Transistor Count Badge (PMOS & NMOS count calculation).
- Universal Gate Conversion Modal (NAND-only & NOR-only equivalent schematics).
- Exportable Truth Table Modal with CSV download support.

### 2. 🧱 Combinational Circuits & 4-Bit ALU (Tab 2)
- Interactive building blocks: **Half Adder**, **Full Adder**, **4-Bit Ripple Carry Adder**, **4-Bit ALU**, **2:1 MUX**, **2-to-4 Decoder**, and **SR Latch**.
- **4-Bit ALU Architecture Engine**: Computes ADD, SUB, AND, OR, XOR operations and updates real-time CPU Status Flags (`Z` Zero, `C` Carry, `V` Overflow, `S` Sign).
- Class 6 & University-level intuitive real-world analogies and explanations.

### 3. 🧮 Custom Boolean Expression & Academic K-Map Solver (Tab 3)
- Full **Quine-McCluskey & Petrick's Prime Implicant Reduction Engine** for 1 to 4 variable expressions (`A, B, C, D`).
- **Multi-Color Prime Implicant Identification**: Highlights adjacent minterm groups (Octets, Quads, Pairs, Singletons) with unique vivid colors and rounded loop borders.
- **Step-by-Step Result Calculation Breakdown**: Displays canonical SOP expansion, prime implicant reduction steps, and final minimal Boolean equations.
- Truth Table generator with active output color coding.

### 4. 🔌 7400 Series IC Chip DIP-14 Visualizer (Tab 4)
- Zero-overlap 14-pin DIP microchip breadboard visualizer (`7400`, `7402`, `7404`, `7408`, `7432`, `7486`).
- Interactive 4-gate pin tester switches (`Pin 1`, `Pin 2`, `Pin 4`, `Pin 5`, etc.) with live internal NAND/NOR/AND/OR gate signal propagation and LED output indicators.

### 5. 📉 Automated Digital Logic Oscilloscope (Tab 5)
- CRT Phosphor multi-channel digital oscilloscope (`CLK`, `Input A`, `Input B`, `Output Y`).
- Real-time signal transition markers (`↑ 1` rising edge, `↓ 0` falling edge) and propagation delay clock cycle calculator.

### 6. 🖥️ 8-Bit CPU Architecture Visualizer (SAP-1 / Von Neumann) (Tab 6)
- Complete SAP-1 / Von Neumann 8-Bit Computer Architecture Simulator.
- **Interactive RAM Memory Table**: Click any row in the 16-byte RAM table to edit assembly instructions (`LDA`, `ADD`, `SUB`, `OUT`, `HLT`) or raw hex/decimal bytes.
- **Animated Central Data Bus Highway**: Glowing data packets (`0x1E`, `0b11100010`) travel between modules along the 8-bit bus during **Fetch (T1-T3)** and **Execute (T4-T6)** cycles (`PC ──► MAR`, `RAM ──► IR`, `ACC ──► ALU`).
- Controls: `⚡ Step Micro-Op`, `▶️ Auto Run`, `⏸️ Pause`, `🔄 Reset`.

### 7. 🔄 Sequential Logic, Shift Registers & FSM State Machine (Tab 7)
- Interactive Shift Registers: **4-Bit SISO**, **4-Bit SIPO**, **4-Bit PIPO**, **Ring Counter**, **Johnson Counter**.
- Displays flip-flop internal terminals (`D`, `CLK`, `Q`, `Q'`), serial input switches, and global clock bus lines.
- **Mealy/Moore FSM Sequence Detector (1011)**: Directed graph rendering state transition arcs ($S_0 \xrightarrow{1} S_1 \xrightarrow{0} S_2 \xrightarrow{1} S_3 \xrightarrow{1} S_1$) with glowing active state bubbles and sequence detection alerts (`🎉 SEQUENCE 1011 DETECTED!`).

### 8. 🔢 IEEE 754 32-Bit Floating-Point & Multi-Base Converter (Tab 8)
- **Visual 32-Bit Bitfield Grid Canvas**: Color-coded bits for Bit 31 (Sign $S$, Red), Bits 30-23 (Biased Exponent $E$, Purple), and Bits 22-0 (Mantissa $M$, Green).
- **Academic Mathematical Breakdown**: Computes unbiased exponent $e = E - 127$, fractional mantissa sum, normalized scientific binary notation ($(-1)^S \times 1.M_2 \times 2^{E-127}$), and reconstructed decimal floating-point value.
- **Multi-Base Signed Suite**: Converts fixed-point binary, 8-bit signed 2's complement, and 16-bit signed 2's complement.

### 9. 🏆 Student Quiz Challenge & 📚 Super Cheat Sheet (Tabs 9 & 10)
- Interactive quiz challenge with instant score feedback.
- 10-category bilingual reference cheat sheet covering gate truth tables, Boolean laws, De Morgan's theorems, K-Map rules, 7400 IC pinouts, and CPU execution cycles.

---

## 🛠️ Installation & Setup

### Prerequisites
- **Python 3.8 or higher**
- `pip` package manager

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/GateFlow2.0.git
cd GateFlow2.0
```

### 2. Install Required Python Packages
```bash
pip install -r requirements.txt
```

### 3. Run GateFlow 2.0

#### On Windows (Double-Click Batch File or Run via Terminal):
```cmd
Run_GateFlow.bat
```
*or:*
```powershell
python GateFlow.py
```

#### On Linux / macOS:
```bash
python3 GateFlow.py
```

---

## 🚀 Native C++ / Rust Extension Bridge (Optional)

GateFlow 2.0 includes a **Hybrid Engine Bridge** (`gateflow_engine_bridge.py`) with C++ (`gateflow_engine.cpp`) and Rust (`gateflow_engine.rs`) native implementations for high-speed simulation, with automatic fallback to optimized Python.

To compile the C++ extension (optional):
```bash
python build_engine.py
```

---

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
| :--- | :--- |
| `Space` | Toggle Clock Signal / Step Clock |
| `Ctrl + R` | Reset Active Circuit / CPU State |
| `Ctrl + T` | Open Truth Table Modal |
| `Ctrl + L` | Toggle Language (English ⇆ বাংলা) |
| `Ctrl + D` | Toggle Theme (Cyberpunk Dark ⇆ Crisp Light) |

---

## 📄 License

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for more information.

---

## 👨‍💻 Author & Acknowledgments

- **Developed for**: Computer Architecture & Digital Logic Design Coursework
- **Frameworks Used**: CustomTkinter, Python `struct`, `itertools`, `re`
