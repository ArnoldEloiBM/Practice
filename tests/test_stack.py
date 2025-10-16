import pytest
from src.stack import Stack

class TestStack:
    def test_push_and_size(self):
        """Test pushing elements increases size correctly."""
        stack = Stack()
        assert stack.size() == 0
        
        stack.push(1)
        assert stack.size() == 1
        
        stack.push(2)
        assert stack.size() == 2
    
    def test_pop_lifo_order(self):
        """Test that pop follows Last In, First Out order."""
        stack = Stack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        
        assert stack.pop() == 3
        assert stack.pop() == 2
        assert stack.pop() == 1
    
    def test_empty_stack_operations(self):
        """Test operations on empty stack raise appropriate errors."""
        stack = Stack()
        
        # Test pop on empty stack
        with pytest.raises(IndexError, match="Cannot pop from empty stack"):
            stack.pop()
        
        # Test peek on empty stack
        with pytest.raises(IndexError, match="Cannot peek at empty stack"):
            stack.peek()
    
    def test_peek_does_not_remove(self):
        """Test that peek returns top element without removing it."""
        stack = Stack()
        stack.push(1)
        stack.push(2)
        
        assert stack.peek() == 2
        assert stack.size() == 2
        assert stack.peek() == 2  # Should still be 2
    
    def test_is_empty(self):
        """Test is_empty method works correctly."""
        stack = Stack()
        assert stack.is_empty() == True
        
        stack.push(1)
        assert stack.is_empty() == False
        
        stack.pop()
        assert stack.is_empty() == True
    
    def test_size_after_operations(self):
        """Test size method reflects correct count after various operations."""
        stack = Stack()
        assert stack.size() == 0
        
        stack.push(1)
        stack.push(2)
        assert stack.size() == 2
        
        stack.pop()
        assert stack.size() == 1
        
        stack.pop()
        assert stack.size() == 0
    
    def test_string_representation(self):
        """Test string representation shows stack correctly."""
        stack = Stack()
        assert str(stack) == "Stack([])"
        
        stack.push(1)
        assert str(stack) == "Stack([1])"
        
        stack.push(2)
        stack.push(3)
        assert str(stack) == "Stack([3, 2, 1])"  # Top to bottom
    
    def test_mixed_data_types(self):
        """Test stack works with different data types."""
        stack = Stack()
        
        stack.push("hello")
        stack.push(42)
        stack.push([1, 2, 3])
        stack.push({"key": "value"})
        
        assert stack.size() == 4
        assert stack.pop() == {"key": "value"}
        assert stack.pop() == [1, 2, 3]
        assert stack.pop() == 42
        assert stack.pop() == "hello"
    
    def test_large_stack(self):
        """Test stack performance with many elements."""
        stack = Stack()
        
        # Add 1000 elements
        for i in range(1000):
            stack.push(i)
        
        assert stack.size() == 1000
        
        # Remove all elements and verify LIFO order
        for i in range(999, -1, -1):
            assert stack.pop() == i
        
        assert stack.is_empty()
    
    def test_peek_after_pop(self):
        """Test peek behavior after pop operations."""
        stack = Stack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        
        assert stack.peek() == 3
        stack.pop()
        assert stack.peek() == 2
        stack.pop()
        assert stack.peek() == 1

