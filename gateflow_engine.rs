// ============================================================================
// GateFlow 2.0 Native Rust Logic Simulation Engine
// High-Speed Nanosecond Logic Gate Evaluation Module for Windows (cdylib)
// ============================================================================

use std::ffi::CStr;
use std::os::raw::c_char;

#[no_mangle]
pub extern "C" fn eval_gate_rs(gate_type: i32, inputs_ptr: *const i32, num_inputs: i32) -> i32 {
    if inputs_ptr.is_null() || num_inputs <= 0 {
        return 0;
    }
    
    let inputs = unsafe { std::slice::from_raw_parts(inputs_ptr, num_inputs as usize) };
    
    match gate_type {
        0 => if inputs.iter().all(|&x| x != 0) { 1 } else { 0 }, // AND
        1 => if inputs.iter().any(|&x| x != 0) { 1 } else { 0 }, // OR
        2 => if inputs[0] == 0 { 1 } else { 0 },                 // NOT
        3 => if inputs.iter().all(|&x| x != 0) { 0 } else { 1 }, // NAND
        4 => if inputs.iter().any(|&x| x != 0) { 0 } else { 1 }, // NOR
        5 => {                                                   // XOR
            let count = inputs.iter().filter(|&&x| x != 0).count();
            if count % 2 == 1 { 1 } else { 0 }
        },
        6 => {                                                   // XNOR
            let count = inputs.iter().filter(|&&x| x != 0).count();
            if count % 2 == 0 { 1 } else { 0 }
        },
        _ => 0,
    }
}

#[no_mangle]
pub extern "C" fn get_engine_version_rs() -> *const c_char {
    CStr::from_bytes_with_nul(b"GateFlow Native Rust Engine v2.0\0")
        .unwrap()
        .as_ptr()
}
