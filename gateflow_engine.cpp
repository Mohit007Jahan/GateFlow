// ============================================================================
// GateFlow 2.0 Native C++ Logic Simulation Engine
// High-Speed Nanosecond Logic Gate Evaluation Module for Windows (DLL)
// ============================================================================

#include <cstdint>
#include <cstring>

#if defined(_WIN32) || defined(_WIN64)
  #define EXPORT_API __declspec(dllexport)
#else
  #define EXPORT_API __attribute__((visibility("default")))
#endif

extern "C" {

// Evaluate single logic gate with up to 4 inputs
// Gate Types: 0=AND, 1=OR, 2=NOT, 3=NAND, 4=NOR, 5=XOR, 6=XNOR
EXPORT_API int32_t eval_gate(int32_t gate_type, const int32_t* inputs, int32_t num_inputs) {
    if (num_inputs <= 0) return 0;
    
    switch (gate_type) {
        case 0: { // AND
            for (int i = 0; i < num_inputs; ++i) {
                if (!inputs[i]) return 0;
            }
            return 1;
        }
        case 1: { // OR
            for (int i = 0; i < num_inputs; ++i) {
                if (inputs[i]) return 1;
            }
            return 0;
        }
        case 2: { // NOT
            return !inputs[0];
        }
        case 3: { // NAND
            for (int i = 0; i < num_inputs; ++i) {
                if (!inputs[i]) return 1;
            }
            return 0;
        }
        case 4: { // NOR
            for (int i = 0; i < num_inputs; ++i) {
                if (inputs[i]) return 0;
            }
            return 1;
        }
        case 5: { // XOR
            int sum = 0;
            for (int i = 0; i < num_inputs; ++i) {
                if (inputs[i]) sum++;
            }
            return (sum % 2 == 1) ? 1 : 0;
        }
        case 6: { // XNOR
            int sum = 0;
            for (int i = 0; i < num_inputs; ++i) {
                if (inputs[i]) sum++;
            }
            return (sum % 2 == 0) ? 1 : 0;
        }
        default:
            return 0;
    }
}

// Evaluate Half Adder: returns Sum & Carry
EXPORT_API void eval_half_adder(int32_t a, int32_t b, int32_t* out_sum, int32_t* out_carry) {
    if (out_sum) *out_sum = a ^ b;
    if (out_carry) *out_carry = a & b;
}

// Evaluate Full Adder: returns Sum & Carry Out
EXPORT_API void eval_full_adder(int32_t a, int32_t b, int32_t cin, int32_t* out_sum, int32_t* out_cout) {
    int s = a ^ b ^ cin;
    int c = (a & b) | (cin & (a ^ b));
    if (out_sum) *out_sum = s;
    if (out_cout) *out_cout = c;
}

// Evaluate 4-Bit Ripple Carry Adder
EXPORT_API int32_t eval_4bit_adder(int32_t val_a, int32_t val_b) {
    return (val_a & 0x0F) + (val_b & 0x0F);
}

// Version metadata check
EXPORT_API const char* get_engine_version() {
    return "GateFlow Native C++ Engine v2.0 (x64 Optimized)";
}

} // extern "C"
