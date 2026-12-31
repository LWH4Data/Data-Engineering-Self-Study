# 0. Overview.
- The smaller the components, the simpler each individual component is likely to be.
- However, the act of subdividing creates additional complexity that was not present before subdivision.
  - Some complexity comes just from the number of components.
  - Subdivision can result in additional code to manage the components.
  - Subdivision creates seperation. The subdivided components will be farther apart than they were before subdivision.
    - If the components are truly independent, then separation is good.
  - Subdivision can result in duplication.
- Bringing pieces of code together is most beneficial if they are closely related.
  - They share information.
  - They are used together.
  - They overlap conceptually, in that there is a simple higher-level category that includes both of the pieces of code.
  - It is hard to understand one of the pieces of code without looking at the other.

<br><br>

# 1. Bring together if information is shared.
- Reading and parsing HTTP requests were split into two methods, but both needed knowledge of the request format.
  - For example, the reading method had to parse the header lines just to find where the request ended.
- When two modules share knowledge of the same design decision, combining them removes the duplication.
- After merging the two classes into one, the code became shorter and simpler.

<br><br>

# 2. Bring together if it will simplify the interface
- When two or more modules are combined into a single module, it may be possible to define an interface for the new-module that is simpler or easier to use than the original interface.

<br><br>

# 3. Bring together to eliminate duplication
- If you fine the same pattern of code repeated over and over, see if you can reorganize the code to eliminate the repetition.
  - One approach is to factor the repeated code out into a seperate method and replace the repeated code snippets with calls to the method.
  - Another way to eliminate duplication is to refactor the code so that the snippet in question only needs to be executed in one place.

<br><br>

# 4. Seperate general-purpose and special-purpose code
- If a module contains a mechanism that can be used for several different purposes, then it should provide just that one general-purpose mechanism.
- Special-purpose code associated with a general-purpose mechanism should normally go in a different module.

<br><br>

# 5. Example: insertion cursor and selection
- Combining the insertion cursor and the selection into one object made the code more complex, not simpler.
  - For example, higher-level code still handled them separately, and the object needed a boolean to know which end of the selection was the cursor.
- Separating them made both the interface and the implementation simpler.
  - For example, a general-purpose Position class replaced both: a selection is two Positions and a cursor is one.
- Being related is not enough reason to combine; combine only when the pieces are closely related.

<br><br>

# 6. Example: seperate class for logging
- Splitting error logging into a separate class added complexity with no benefit.
  - For example, each logging method was a single line of code used in only one place, yet needed lengthy documentation.
- The logging methods and their call sites were too dependent on each other.
  - For example, readers had to flip between the call site and the logging method to understand either one.
- It is better to remove the logging methods and write the log statements where the errors are detected.

<br><br>

# 7. Splitting and joining methods
- Length by itself is rarely a good reason for splitting up a method.
  - Splitting up a method introduces additional interfaces, which add to complexity.
  - You shouldn't break up a method unless it makes the overall system simpler.
  - Long method aren't alwats bad.
- Methods containing hundreds of lines of code are fine if they have a simple signature and are easy to read. These methods are deep.
- Each method should do one thing and do it completely.
- If you make a split of this form and then find yourself flipping back and forth between the parent and child to understand how they work together, that is a red flag("Conjoined Methods").
- There are more details about example in the book.

<br><br>

# 8. A different opinion: Clean Code
-  Robert Martin argues that functions should be broken up based on length alone.
- If functions are made too small, they lose their independence, resulting in conjoined functions that must be read and understood together.
  - Depth is more important than length: first make functions deep, then try to make them short enough to be easily read.