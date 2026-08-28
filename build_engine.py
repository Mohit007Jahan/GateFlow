import os
import shutil
import subprocess
import sys

def build_cpp_engine():
    """Compiles gateflow_engine.cpp into gateflow_engine.dll on Windows"""
    cpp_file = "gateflow_engine.cpp"
    dll_file = "gateflow_engine.dll"

    if not os.path.exists(cpp_file):
        print(f"[!] Source file {cpp_file} not found.")
        return False

    gxx = shutil.which("g++")
    cl = shutil.which("cl")

    if gxx:
        print(f"[+] Compiling C++ Engine with GCC (g++): {gxx}")
        cmd = [gxx, "-O3", "-shared", "-o", dll_file, cpp_file]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0 and os.path.exists(dll_file):
            print(f"[✓] Successfully built native C++ engine DLL: {dll_file}")
            return True
        else:
            print(f"[!] Compilation failed:\n{res.stderr}")

    elif cl:
        print(f"[+] Compiling C++ Engine with MSVC (cl): {cl}")
        cmd = ["cl", "/LD", "/O2", cpp_file, f"/Fe:{dll_file}"]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0 and os.path.exists(dll_file):
            print(f"[✓] Successfully built native C++ engine DLL: {dll_file}")
            return True

    else:
        print("[-] Neither g++ nor MSVC (cl) was found on PATH.")
        print("[-] GateFlow will cleanly use the optimized Python engine fallback.")
        return False

def build_rust_engine():
    """Compiles gateflow_engine.rs into gateflow_engine.dll if rustc is installed"""
    rs_file = "gateflow_engine.rs"
    dll_file = "gateflow_engine_rs.dll"

    if not os.path.exists(rs_file):
        return False

    rustc = shutil.which("rustc")
    if rustc:
        print(f"[+] Compiling Rust Engine with rustc: {rustc}")
        cmd = [rustc, "--crate-type", "cdylib", "-O", "-o", dll_file, rs_file]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0 and os.path.exists(dll_file):
            print(f"[✓] Successfully built native Rust engine DLL: {dll_file}")
            return True

    return False

if __name__ == "__main__":
    print("=== GateFlow 2.0 Native Engine Builder ===")
    built_cpp = build_cpp_engine()
    built_rs = build_rust_engine()
    
    if not built_cpp and not built_rs:
        print("\n[i] Note: To build native C++/Rust DLLs in the future:")
        print("    - For C++: Install MinGW (g++) or Visual Studio (MSVC) & add to PATH.")
        print("    - For Rust: Install Rust (`rustup`) & add `rustc` to PATH.")
        print("    Then run: python build_engine.py")
