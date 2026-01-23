# Stack Execution & Expression Evaluation Simulator

## Project Overview

This project is an interactive *Stack Execution Simulator* that visually demonstrates how stacks are used in program execution and expression evaluation. It combines backend execution tracing, stack frame modeling, and a web-based UI to help learners understand runtime stack behavior in a clear and intuitive way.

The simulator has been *extended into a menu-driven system* supporting multiple execution modes while preserving all original features such as stack animation, frame pointer movement, stack unwinding, and detailed textual explanations.

---

## Objectives

- Simulate real-world *runtime stack behavior*
- Visualize *stack frames, stack pointer (SP), and frame pointer (FP)*
- Demonstrate *function calls and nested function calls*
- Show *standard stack-based evaluation of postfix and prefix expressions*
- Provide *step-by-step animated execution*
- Support *textual and voice-based explanations* for better understanding

---

## Menu-Driven Execution Modes

The system presents the user with four execution options:

### 1. Function / Subroutine Execution
- Simulates a single function call
- One stack frame is created and later unwound
- Demonstrates basic call–return behavior

### 2. Nested Function / Nested Subroutine Execution
- Simulates functions calling other functions
- Multiple stack frames are pushed and popped
- Demonstrates nesting and recursion concepts

### 3. Postfix Expression Evaluation
- Uses standard DSA postfix evaluation algorithm
- Operands are pushed onto the stack
- Operators pop operands, compute results, and push them back
- No stack frame levels are used (evaluation stack only)

### 4. Prefix Expression Evaluation
- Uses standard DSA prefix evaluation algorithm
- Expression is scanned from right to left
- Stack stores operands and intermediate results
- No function stack frames involved

---

## Stack Frame Design (Function & Nested Function Modes)

Each function call creates a *stack frame* with the following logical structure:

### Stack Levels

| Level | Contents |
|------|----------|
| Level 1 | Parameters |
| Level 2 | Return Address |
| Level 2 | Old Frame Pointer |
| Level 3 | Saved Registers |
| Level 3 | Local Variables |

### Memory Rules

- Stack Pointer (SP) starts at *1000*
- Each stack slot occupies *4 bytes*
- Stack grows *downward*
- Every slot has a *decimal memory address*
- Addresses and levels are displayed beside stack blocks

---

## Stack Operations

### Stack Creation
- Stack frames are built on function calls
- Slots are pushed in correct order based on levels

### Unwind Stack
- Stack Pointer pops elements *one by one*
- Each pop is animated
- A description is generated for every pop operation

### Frame Pointer (FP)
- FP is a *visual pointer*
- FP can move up or down using buttons
- Highlights the currently accessed stack slot
- FP movement does not alter stack contents (conceptual correctness)

---

## Voice-Based Description Feature

All textual descriptions shown during execution are also *read aloud* using browser-based text-to-speech.

Voice narration includes:
- Stack push events
- Stack pop events
- Frame pointer movement
- Expression evaluation steps

This feature improves accessibility and enhances conceptual clarity during demonstrations.

---

## Expression Evaluation Logic

### Postfix Evaluation
- Expression scanned left to right
- Operands pushed onto stack
- Operator pops operands, evaluates, and pushes result

### Prefix Evaluation
- Expression scanned right to left
- Operands pushed onto stack
- Operator pops operands, evaluates, and pushes result

### Key Difference from Function Mode
- No stack frame levels
- Stack represents an *evaluation stack*
- Same visualization engine is reused

---

## System Architecture