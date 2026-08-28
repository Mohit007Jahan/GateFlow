import ctypes
import os
import sys

# Gate Types Mapping
GATE_TYPES_MAP = {
    "AND": 0, "OR": 1, "NOT": 2, "NAND": 3, "NOR": 4, "XOR": 5, "XNOR": 6
}

_cpp_dll = None
_rust_dll = None
_engine_name = "Optimized Python Engine (Fallback)"

def _load_native_libraries():
    global _cpp_dll, _rust_dll, _engine_name
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    cpp_path = os.path.join(base_dir, "gateflow_engine.dll")
    rust_path = os.path.join(base_dir, "gateflow_engine_rs.dll")

    # 1. Try C++ DLL
    if os.path.exists(cpp_path):
        try:
            _cpp_dll = ctypes.CDLL(cpp_path)
            _cpp_dll.eval_gate.argtypes = [ctypes.c_int32, ctypes.POINTER(ctypes.c_int32), ctypes.c_int32]
            _cpp_dll.eval_gate.restype = ctypes.c_int32
            
            _cpp_dll.get_engine_version.restype = ctypes.c_char_p
            ver = _cpp_dll.get_engine_version().decode('utf-8')
            _engine_name = f"Native C++ Engine ({ver})"
            return
        except Exception as e:
            _cpp_dll = None

    # 2. Try Rust DLL
    if os.path.exists(rust_path):
        try:
            _rust_dll = ctypes.CDLL(rust_path)
            _rust_dll.eval_gate_rs.argtypes = [ctypes.c_int32, ctypes.POINTER(ctypes.c_int32), ctypes.c_int32]
            _rust_dll.eval_gate_rs.restype = ctypes.c_int32
            
            _rust_dll.get_engine_version_rs.restype = ctypes.c_char_p
            ver = _rust_dll.get_engine_version_rs().decode('utf-8')
            _engine_name = f"Native Rust Engine ({ver})"
            return
        except Exception as e:
            _rust_dll = None

_load_native_libraries()

def get_engine_info():
    return _engine_name

def evaluate_gate_native(gate_type_str, inputs):
    """
    Evaluates a logic gate using C++ DLL (if available), Rust DLL, or pure Python fallback.
    """
    if not inputs:
        return False

    gate_code = GATE_TYPES_MAP.get(gate_type_str, 0)
    c_inputs = (ctypes.c_int32 * len(inputs))(*[int(x) for x in inputs])

    # 1. C++ Acceleration
    if _cpp_dll:
        res = _cpp_dll.eval_gate(gate_code, c_inputs, len(inputs))
        return bool(res)

    # 2. Rust Acceleration
    if _rust_dll:
        res = _rust_dll.eval_gate_rs(gate_code, c_inputs, len(inputs))
        return bool(res)

    # 3. Pure Python Fallback
    if gate_type_str == "AND":
        return all(inputs)
    elif gate_type_str == "OR":
        return any(inputs)
    elif gate_type_str == "NOT":
        return not inputs[0]
    elif gate_type_str == "NAND":
        return not all(inputs)
    elif gate_type_str == "NOR":
        return not any(inputs)
    elif gate_type_str == "XOR":
        return sum(inputs) % 2 == 1
    elif gate_type_str == "XNOR":
        return sum(inputs) % 2 == 0
    return False


if __name__ == "__main__":
    print(f"[GateFlow Bridge] Active Simulation Engine: {get_engine_info()}")
    print(f"Test AND([1, 1]): {evaluate_gate_native('AND', [True, True])}")
    print(f"Test NAND([1, 1]): {evaluate_gate_native('NAND', [True, True])}")
