# C++ for Python

I wanted a quick document that compares the two languages side by side. Skim it to refresh your memory on key C++ concepts without spending hours poring over dry technical manuals. It's nowhere near as complete as https://en.cppreference.com/, it just aims to get you started quickly. Each example is shown like a diff: green `+` lines are the Python you already know, red `-` lines are the C++ you'd write instead.

## Primitive Types

```diff
+ # python
+ x: int = 10
+ x: float = 10.1
+ x: char = 'a' 
+ x: str = "abc"
+ x: bool = True
+ x: None = None
+
- // c++
- int x = 10;
- float x = 10.1;
- char x = 'a';
- string x = "abc"; // #include <string.h>
- bool x = true;
- std::nullptr_t x = nullptr; // #include <cstddef>
```


## Int

```diff
+ # python
+ # str to int
+ num = int("10")  # 10
+
+ # int to str
+ number = str(42)    # "42" 
+
- // c++
- #include <string>
-
- // string to int
- int num = std::stoi("10")      // 10
-
- // int to string
- string number = std::to_string(42); // "42"
```


## Float


```diff
+ # python
+ # str to int
+ num = float("10.1")  # 10.1
+
+ # int to str
+ number = str(42.24)    # "42.24" 
+
- // c++
- #include <string>
-
- // string to int
- int num = std::stof("10.1")      // 10.1
- double num_double = std::stod("10.1");
-
- // int to string
- string number = std::to_string(42.24); // "42.24"
```



### Division and Modulo

```diff
+ # python
+ quotient, reminder = divmod(10,3)
+
+ # quotient = 3, reminder = 1
+
- // c++
- auto [quotient, reminder] = std::div(10, 3);
-
- //  quotient = 3, reminder = 1
```


## Char

```diff
+ # python
+ # int to char
+ asciiValue: int = 65;
+ character: str = chr(asciiValue);  # "A"
+
+ # char to int (ascii ordinal)
+ a: str = 'a';
+ int_a: int = ord(a);                # 97
+
- // c++
- // int to char
- int asciiValue = 65;
- char character = char(asciiValue);  // 'A'
-
- // char to int (ascii ordinal)
- char a = 'a';
- int int_a = int(a);                // 97
- int int_a = (int) a;               // 97
```


## String
> `str` in Python is immutable, whereas `string` in C++ is mutable

```diff
+ # python
+ hello = "Hello"
+ length: int = len(hello) # 5
+
+ char_at_1: chr = hello[1] # 'e'
+
+ # check equality
+ hello == "Hello" # True
+
+ # string concatenation
+ hello + ", " + "World!" # "Hello, World!"
+
+ # emptyness check
+ "" is None # True
+
+ # str in list of chars
+ data = list(hello)     # ['H', 'e', 'l', 'l', 'o']
+
+
- // c++
- #include <string>
- #include <vector>
-
- std::string hello = "Hello";
- size_t length = hello.length();  // 5
- // `hello.size()` also works
-
- // check equality
- hello == "Hello"; // true
-
- // string concatenation
- hello + ", " + "World!" // "Hello, World!"
-
- char char_at_1 = hello[2]; // 'e'
-
- // emptyness check
- std::string emptyString = "";
- emptyString.empty() // true
-
- std::vector<char> data(str.begin(), str.end());
-
- // eq
- // std::copy(str.begin(), str.end(), std::back_inserter(data));
```



## Bool

```diff
+ # python
+ a: bool = True
+ b: bool = False
+
+ a and b # False
+ a or b  # True
+ not a   # False
+
- // c++
- bool a = true;
- bool b = false;
-
- a and b; // false
- a or b;  // true
- not a;   // false
```


In `Python`
Source: https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not

| Operation | Result                                     | Notes |
| --------- | ------------------------------------------ | ----- |
| `x or y`  | if _x_ is true, then _x_, else _y_         | (1)   |
| `x and y` | if _x_ is false, then _x_, else _y_        | (2)   |
| `not x`   | if _x_ is false, then `True`, else `False` | (3)   |
Notes:
1. This is a short-circuit operator, so it only evaluates the second argument if the first one is false.
2. This is a short-circuit operator, so it only evaluates the second argument if the first one is true.
3. `not` has a lower priority than non-Boolean operators, so `not a == b` is interpreted as `not (a == b)`, and `a == not b` is a syntax error.

In `C++`

Source: https://en.cppreference.com/w/cpp/language/operator_logical

| Operator name           | Syntax                   | [Over​load​able](https://en.cppreference.com/w/cpp/language/operators "cpp/language/operators") | Prototype examples (for class T)       |                                           |
| ----------------------- | ------------------------ | ----------------------------------------------------------------------------------------------- | -------------------------------------- | ----------------------------------------- |
| Inside class definition | Outside class definition |                                                                                                 |                                        |                                           |
| negation                | not a<br><br>!a          | Yes                                                                                             | bool T::operator!() const;             | bool operator!(const T &a);               |
| AND                     | a and b<br><br>a && b    | Yes                                                                                             | bool T::operator&&(const T2 &b) const; | bool operator&&(const T &a, const T2 &b); |
| inclusive OR            | a or b<br><br>a \| b     | Yes                                                                                             | bool T::operator\|(const T2 &b) const; | bool operator\|(const T &a, const T2 &b); |

**Notes**  

- The keyword-like forms (and,or,not) and the symbol-like forms (&&,|,!) can be used interchangeably (see [alternative representations](https://en.cppreference.com/w/cpp/language/operator_alternative "cpp/language/operator alternative")).
- All built-in operators return bool, and most [user-defined overloads](https://en.cppreference.com/w/cpp/language/operators "cpp/language/operators") also return bool so that the user-defined operators can be used in the same manner as the built-ins. However, in a user-defined operator overload, any type can be used as return type (including void).
- Built-in operators `**&&**` and `**|**` perform short-circuit evaluation (do not evaluate the second operand if the result is known after evaluating the first), but overloaded operators behave like regular function calls and always evaluate both operands.

## None vs `nullptr`

Python's `None` is similar to C++ `nullptr`. C++ `nullptr` is also used to find end of an iterator whereas in Python the iterator terminates with an Exception.

---

## Lists, Iterators

```diff
+ # python
+ a = [1, 2, 3]
+ reverse(a)  # [3, 2, 1]
+ len(a)      # 3
+
+ a.append(4)
+ for x in a:
+ 	print(a)
+
+ list_of_3_same_value_100 = [100] * 3
+
+ a = [1, 2, 4, 5]
+ a.insert(2, 3) # (index, value) # [1, 2, 3, 4, 5]
+
+
+ # look at last element
+ a[-1]  # 5
+ a.pop() # 5 and `a` becomes [1, 2, 3, 4]
+
+
- // c++
- #include <vector>
- #include <algorithm>  # std::reverse
-
- std::vector<int> a = {1, 2, 3};
-
- // inplace reverse
- std::reverse(a.begin(), a.end()); // {3, 2, 1}
-
- a.push_back(4);
-
- for (auto x: a) {
- 	std::cout << x << std::endl;
- }
-
- std::vector<int> list_of_3_same_value_100 (/*size=*/3, /*value=*/100);
-
- std::vector<int> a = {1, 2, 4, 5}; 
- a.insert(a.begin() + 2, 3);  // {1, 2, 3, 4, 5}
- // insert from the end will also work
- // a.insert(a.end() - 1, 10);
-
- // look at last element
- a.back()  // 5
- a.pop_back()   // doesn't return 5 and `a` becomes [1, 2, 3, 4]
-
-
```

---

## HashMap


```diff
+ # python
+ from collections import defaultdict
+
+ map = defaultdict(int)
+ map[1] = 1
+ map[2] = 3
+
+ for i in range(4):
+ 	print(f"map[{i}] -> {map[i]}")
+
+ # map[0] -> 0
+ # map[1] -> 1
+ # map[2] -> 3
+ # map[3] -> 0
+
+ # check key exists
+ 5 in map  # False
+
+ # deleting a key
+ del map[2]
+
- // c++
- unordered_map<int, size_t> map = {{1, 1}, {2, 3}};
-
- for (int i = 1; i < 4; i++) {
- 	// equivalent to defaultdict
- 	// inserts key, value if the key is not found in the `map`
-     auto emplace_pair = map.emplace(i, 0);
-     std::cout << "map[" << i << "] -> " << map[i] << std::endl;  
- }
-
- // map[0] -> 0
- // map[1] -> 1
- // map[2] -> 3
- // map[3] -> 0
-
- // C++20 introduced contains
- map.contains(5)            // false
-
- // for C++17 and below
- map.find(5) != map.end()  // true iff the key exists
-                           // false
-
- # deleting a key
- map.erase(2);
```


---

## Swap
The swap in Python is just amazing. Why can't all the other languages copy this! In C++'s defense `std::swap` is not that bad;

```diff
+ # python
+ x = 10
+ y = 5
+ print("Before swap:")
+ print(f"{x=} {y=}")
+ print("After swap:")
+ print(f"{x=} {y=}")
+
+ # Before swap:
+ # x=10 y=5
+
+ # After swap:
+ # x=5 y=10
+
+ # just a python thing
+ a, b, c, d = 1, 2, 3, 4
+ a, b, c, d = d, c, b, a
+
+ print(f"{a=} {b=} {c=} {d=}")
+
+ # a=4 b=3 c=2 d=1
+
- // c++
- int x = 10;
- int y = 5;
-
- std::cout << "Before swap:" << std::endl;
- std::cout << "x: " << x << " y: " << y << std::endl;
- std::swap(x, y);
-
- std::cout << "After swap:" << std::endl;
- std::cout << "x: " << x << " y: " << y << std::endl;
-
- // Before swap:
- // x: 10 y: 5
-
- // After swap:
- // x: 5 y: 10
```


---

## Class and structs

C++ `struct`s are equivalent to `namedtuple` in Python but more powerful that the `namedtuple`. The C++ `struct` can have functions, constructors and destructors.

```diff
+ # python
+ # Basic example
+ Point = namedtuple('Point', ['x', 'y'])
+ p = Point(11, y=22)     # instantiate with positional or keyword arguments
+ p[0] + p[1]             # indexable like the plain tuple (11, 22)
+ x, y = p                # unpack like a regular tuple
+ x, y
+
+ p.x + p.y               # fields also accessible by name
+ p                       # readable __repr__ with a name=value style
+
- // c++
- #include <iostream>
-
- struct coordinate {
-     int x = 5;
-     int y;
-
-     coordinate(int _y): x(10) { // constructors
-         y = _y;
-     }
-
-     coordinate(int _x, int _y) {
-         x = _x;
-         y = _y;
-     }
-
-     coordinate() {
-         y = 20;
-     }
- 	~coordinate() {} // destructor
-
-     void print() {
-         std::cout << "(" <<  x << " , " << y << ")" << std::endl;
-     }
- };
-
-
- // Write C++ code here
- coordinate c1;
- // coordinate()
- c1.print();
- c1.x = 100;
- c1.y = 200;
- c1.print();
-
- coordinate c2(20);
- // coordinate(int _y): x(10)
- c2.print();
-
- coordinate c3 = {-1, -1};
- // coordinate(int _x, int _y)
- c3.print();
-
```


---

## Tuple

Similar to Python's `tuple` type, C++ has `std::tuple` from `tuple` header and `pair` a special case of `tuple` with two elements to offer. This comes handy when a function has to return more than one value. Things of similar context can be grouped into a `tuple` or `pair`.

The key difference is `tuple` in Python is immutable whereas in C++ `std::tuple` and `std::pair` are mutable containers.

```diff
+ # python
+ point = (1, 1)
+ point[0], point[1] # 1, 1
+
+ student = ("John Doe", 1, 2.3)
+ # syntatic destructure
+ name, age, score = student
+
- // c++
- #include <iostream>
- #include <tuple>
- #include <utility>
- #include <string>
-
- std::pair<int, int> point = {1, 1};
- std::cout << point.first << " " << point.second << std::endl; // 1 1
-
-
- std::tuple<std::string, int, float> student = {"John Doe", 1, 1.2};
-
- # syntatic destructure
- const auto& [name, age, score] = student;
- std::cout 
- 	<< "Name: " << name
- 	<< " Age: " << age
- 	<< " Score: " << score
- 	<< std::endl;
- // Name: John Doe Age: 1 Score: 1.2
```



---

## Walrus operator
The walrus operator `:=` was introduced in Python in 3.8. To learn more checkout the [Real Python's blog](https://realpython.com/python-walrus-operator/)
Python

```python
def a_costly_fn():
	return False


if (a := a_costly_fn()):
	print(f"Inside the true branch {a}")
else:
	print(f"Inside the false branch {a}")

```


With C++ this concept is baked within the assignment operator ` = `.

```cpp
bool a_costly_fn() {
    // mocks a costly function
    return false;
}


// call and store a costly function, andalso use the output
if (auto a = a_costly_fn()) {
	std::cout << "inside the true arm " << std::boolalpha << a << std::endl;
} else {
	std::cout << "inside the false arm " << std::boolalpha << a << std::endl;
}

// inside the false arm false
```

This [SO answer](https://stackoverflow.com/a/68870111) was super useful. Shout out to [Remy Lebeau](https://stackoverflow.com/users/65863/remy-lebeau)!

---

## Foot Note
1. Runestone academy's [C++ for Python Programmers](https://runestone.academy/ns/books/published/cpp4python/index.html) is great.
2. [Hacking C++](https://hackingcpp.com/) is an amazing website, covers most topics.