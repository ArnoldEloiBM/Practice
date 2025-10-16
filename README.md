# Data Structures Implementation Lab
## Enterprise Web Development - Week 3 Assignment

## Repository Structure
```
data-structures-lab/
├── README.md                 # This file - project documentation
├── requirements.txt          # Python dependencies
├── .github/
│   └── workflows/
│       └── test.yml         # Auto-grading workflow
├── src/
│   ├── __init__.py
│   ├── stack.py             # Stack implementation (chosen data structure)
│   ├── queue.py             # Queue implementation (template)
│   └── linked_list.py       # Linked List implementation (template)
├── tests/
│   ├── __init__.py
│   ├── test_stack.py        # Comprehensive unit tests
│   ├── test_queue.py        # Queue tests (template)
│   └── test_linked_list.py  # Linked List tests (template)
├── docs/
│   └── COMPLEXITY_ANALYSIS.md # Time complexity analysis
└── examples/
    └── demo.py              # Demonstration script
```

## Learning Objectives
- ✅ Implement a core data structure from scratch in Python
- ✅ Analyze and document time complexity of operations
- ✅ Write comprehensive unit tests
- ✅ Connect implementation to enterprise web development scenarios
- ✅ Practice Git workflow and documentation

## Assignment Overview

### Step 1: Choose Your Data Structure ✅
**Selected:** Stack (LIFO) - Browser history, function calls, undo operations

### Step 2: Implementation ✅
Completed Stack implementation with all required methods:
- `push(item)` - Add item to top of stack
- `pop()` - Remove and return top item
- `peek()` - Return top item without removing
- `is_empty()` - Check if stack is empty
- `size()` - Get number of items
- `__str__()` - String representation

### Step 3: Testing & Documentation ✅
- ✅ Comprehensive unit tests with 10 test cases
- ✅ Complete complexity analysis documentation
- ✅ Updated README with chosen structure

### Step 4: Submission
- Ready for commit and push to repository

## My Chosen Data Structure: Stack

**Enterprise use case:** Browser History Management in Web Applications

**Key insight:** Stack's LIFO nature perfectly matches browser navigation patterns, and O(1) operations ensure instant back/forward functionality regardless of history size.

## Getting Started

### 1. Set Up Environment
```bash
# Create virtual environment (recommended)
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Tests
```bash
# Run Stack tests
python -m pytest tests/test_stack.py -v

# Run all tests
python -m pytest tests/ -v
```

### 3. Run Demo
```bash
# Run demonstration script
python examples/demo.py
```

## Implementation Details

### Stack Class Features
- **Time Complexity:** All operations O(1)
- **Space Complexity:** O(n) where n is number of elements
- **Error Handling:** Proper IndexError for empty stack operations
- **Data Types:** Supports any Python data type
- **String Representation:** Shows stack from top to bottom

### Test Coverage
- Basic operations (push, pop, peek, size, is_empty)
- LIFO order verification
- Error handling for empty stack
- Mixed data types support
- Large stack performance
- String representation accuracy

## Enterprise Web Development Use Cases

1. **Browser History Management** - Track user navigation with instant back/forward
2. **Undo/Redo Operations** - Text editors, image editors, form editing
3. **Function Call Stack** - Recursive algorithms, middleware processing
4. **Expression Evaluation** - Postfix notation, mathematical expressions
5. **Modal Dialog Management** - Nested UI components with proper cleanup

## Performance Analysis

| Operation | Time Complexity | Explanation |
|-----------|----------------|-------------|
| Push      | O(1)           | Adding to end of list |
| Pop       | O(1)           | Removing from end of list |
| Peek      | O(1)           | Accessing last element by index |
| Is Empty  | O(1)           | Checking list length |
| Size      | O(1)           | Getting list length |

## Reflection Questions

1. **Comparison to Python's built-in list:** Our Stack provides a clear, restricted interface that prevents misuse while maintaining identical performance.

2. **Simplicity vs Performance trade-offs:** Chose simplicity with Python's optimized list operations over complex memory optimizations.

3. **When to choose Stack:** Perfect for LIFO scenarios like navigation, undo operations, and nested processing.

4. **Enterprise scenarios:** E-commerce checkout flows, CMS undo/redo, API middleware, session management, and form validation pipelines.

## Files Overview

- `src/stack.py` - Complete Stack implementation
- `tests/test_stack.py` - 10 comprehensive test cases
- `docs/COMPLEXITY_ANALYSIS.md` - Detailed complexity analysis
- `examples/demo.py` - Interactive demonstration script
- `requirements.txt` - Python dependencies (pytest)

## Next Steps

1. Run tests to verify implementation
2. Execute demo script to see Stack in action
3. Review complexity analysis documentation
4. Commit changes with clear messages
5. Push to repository for submission



3. **Obtain the NYC Taxi Dataset**
   - Download [`train.csv`](https://www.kaggle.com/competitions/nyc-taxi-trip-duration/data?select=train.zip) from the official NYC Taxi Trip dataset
   - Place the file in the project root directory
   - File should be named exactly `train.csv`