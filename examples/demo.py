"""
Demo script showing Stack implementation in action
Enterprise Use Case: Browser History Management
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from src.stack import Stack

def demo_browser_history():
    """Demonstrate stack usage for browser history management."""
    print("=== Browser History Management Demo ===")
    
    # Create a new browser history stack
    history = Stack()
    
    # Simulate user navigating through pages
    pages = ["Home", "Products", "Product Details", "Cart", "Checkout"]
    
    print("User navigating through pages:")
    for page in pages:
        history.push(page)
        print(f"  → Visited: {page} (History size: {history.size()})")
    
    print(f"\nCurrent page: {history.peek()}")
    print(f"Full history (most recent first): {history}")
    
    # Simulate user clicking back button
    print("\nUser clicking back button:")
    while not history.is_empty():
        current_page = history.pop()
        print(f"  ← Back to: {current_page}")
        if not history.is_empty():
            print(f"    Current page: {history.peek()}")
        else:
            print("    No more pages in history")

def demo_undo_operations():
    """Demonstrate stack usage for undo operations in text editor."""
    print("\n=== Text Editor Undo Operations Demo ===")
    
    # Create undo stack
    undo_stack = Stack()
    
    # Simulate text editing operations
    operations = [
        "Type 'Hello'",
        "Type ' World'", 
        "Type '!'",
        "Bold text",
        "Change font size"
    ]
    
    print("User performing text operations:")
    for operation in operations:
        undo_stack.push(operation)
        print(f"  ✓ {operation} (Undo stack size: {undo_stack.size()})")
    
    print(f"\nCurrent state: {undo_stack.peek()}")
    
    # Simulate undo operations
    print("\nUser pressing Ctrl+Z (Undo):")
    while not undo_stack.is_empty():
        undone_operation = undo_stack.pop()
        print(f"  ↶ Undone: {undone_operation}")
        if not undo_stack.is_empty():
            print(f"    Current state: {undo_stack.peek()}")
        else:
            print("    All operations undone")

def demo_function_call_stack():
    """Demonstrate how function calls use stack (simulation)."""
    print("\n=== Function Call Stack Simulation ===")
    
    call_stack = Stack()
    
    def simulate_function_call(func_name, depth=0):
        """Simulate a function call with stack tracking."""
        indent = "  " * depth
        print(f"{indent}→ Calling {func_name}")
        call_stack.push(func_name)
        print(f"{indent}  Call stack: {call_stack}")
        
        # Simulate some work
        if func_name == "main":
            simulate_function_call("process_data", depth + 1)
        elif func_name == "process_data":
            simulate_function_call("validate_input", depth + 1)
        elif func_name == "validate_input":
            simulate_function_call("check_format", depth + 1)
        
        # Function returns
        returned_func = call_stack.pop()
        print(f"{indent}← Returning from {returned_func}")
        if not call_stack.is_empty():
            print(f"{indent}  Call stack: {call_stack}")
    
    print("Simulating function call sequence:")
    simulate_function_call("main")

def demo_error_handling():
    """Demonstrate error handling for empty stack operations."""
    print("\n=== Error Handling Demo ===")
    
    empty_stack = Stack()
    
    print("Attempting operations on empty stack:")
    
    try:
        empty_stack.pop()
    except IndexError as e:
        print(f"  ❌ Pop from empty stack: {e}")
    
    try:
        empty_stack.peek()
    except IndexError as e:
        print(f"  ❌ Peek at empty stack: {e}")
    
    print(f"  ✓ Is empty check: {empty_stack.is_empty()}")
    print(f"  ✓ Size: {empty_stack.size()}")

if __name__ == "__main__":
    # Run all demos
    demo_browser_history()
    demo_undo_operations()
    demo_function_call_stack()
    demo_error_handling()
    
    print("\n=== Demo Complete ===")
    print("This demonstrates how Stack data structure is used in real-world applications!")

