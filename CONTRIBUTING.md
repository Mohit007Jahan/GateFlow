# Contributing to GateFlow 2.0

Thank you for your interest in contributing to **GateFlow 2.0**! 

## How to Contribute

1. **Fork the Repository**: Click the `Fork` button at the top right of this repository.
2. **Clone your Fork**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/GateFlow2.0.git
   cd GateFlow2.0
   ```
3. **Create a Feature Branch**:
   ```bash
   git checkout -b feature/amazing-feature
   ```
4. **Make Your Changes**: Add new logic gates, combinational blocks, CPU instructions, or UI themes in `GateFlow.py`.
5. **Test Your Changes**:
   ```bash
   python GateFlow.py
   ```
6. **Commit & Push**:
   ```bash
   git commit -m "Add amazing feature"
   git push origin feature/amazing-feature
   ```
7. **Open a Pull Request**: Submit a Pull Request targeting the `main` branch.

---

## Code Guidelines
- Maintain CustomTkinter styling standards.
- Add bilingual support (`EN` & `BN`) for new text labels.
- Ensure all canvas drawings handle `<Configure>` window resizing gracefully.
