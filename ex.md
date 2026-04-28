# Advanced Python OOP: Multimedia Library System

## Objective
Design a robust library management system to demonstrate mastery of **Constructors**, **Encapsulation (Privacy/Properties)**, **Inheritance**, and **Dunder (Magic) Methods**.

## 1. Base Class: `LibraryItem`
The base class defines the core interface and shared data integrity logic.

### Attributes
* `title` (Public): String.
* `_item_id` (Protected): String.
* `__status` (Private): String. Default: `"Available"`.

### Logic
* **Constructor (`__init__`)**: Standard initialization.
* **Encapsulation**:
    * Implement `@property` for `status` to provide read access to `__status`.
    * Implement `@status.setter` with validation. Only allow values in `["Available", "Checked Out"]`. Raise a `ValueError` for unauthorized states.
* **Dunder Methods**:
    * `__str__`: Return a readable string: `"Title (ID)"`.
    * `__repr__`: Return a technical string: `LibraryItem(title='...', item_id='...')`.
    * `__eq__`: Compare instances based on `_item_id`. Ensure you handle type checking (return `NotImplemented` if types are incompatible).

## 2. Subclasses: `Book` and `Magazine`
Extend the base class to handle specific media types.

### `Book`
* **Attributes**: Adds `author` (string).
* **Constructor**: Use `super().__init__`.
* **Dunder Methods**: Override `__repr__` to include the `author` attribute.

### `Magazine`
* **Attributes**: Adds `issue_number` (int).
* **Constructor**: Use `super().__init__`.
* **Dunder Methods**: Override `__repr__` to include the `issue_number` attribute.

---

## 3. Implementation Requirements
1. **Name Mangling**: Ensure `__status` is not accessible directly from an instance via `obj.__status`.
2. **Polymorphism**: The test script should handle a collection of mixed `Book` and `Magazine` objects interchangeably.
3. **DRY Principle**: Use `super()` effectively to avoid repeating initialization logic in subclasses.

---

## 4. Test Script (Expected Output)

```python
def test_library_system():
    # 1. Initialization
    b1 = Book("Clean Code", "B101", "Robert Martin")
    b2 = Book("Clean Code", "B101", "Robert Martin") # Duplicate ID for equality test
    m1 = Magazine("Wired", "M500", 312)

    # 2. Test Dunders (__str__ and __repr__)
    print(f"Str: {b1}")             # Expected: Clean Code (B101)
    print(f"Repr: {repr(m1)}")      # Expected: Magazine(title='Wired', item_id='M500', issue=312)

    # 3. Test Equality (__eq__)
    print(f"Equality test: {b1 == b2}") # Expected: True

    # 4. Test Encapsulation
    print(f"Initial Status: {b1.status}")
    b1.status = "Checked Out"       # Valid
    
    try:
        b1.status = "Maintenance"   # Invalid
    except ValueError as e:
        print(f"Caught expected error: {e}")
