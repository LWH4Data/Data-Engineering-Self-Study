# 0. Overview
- In a well-designed system, each layer provides a different abstraction from the layers above and below it.
- If a system contrains adjacent layers with similar abstractions, this is a red flag that suggests a problem with the class decomposition.

<br><br>

# 1. Pass-through methods
- A pass-through method is one that does little except invoke another method, whose <strong>signature is similar or identical</strong> to that of the calling method.
- Pass-through methods make classes shallower: they increase complexity of the class, which adds complexity, but they don't increase the total functionality of the system.
  - Pass-through methods also create dependencies between classes.
- Path-through methods indicate that there is confusion over the division of responsibility between classes.
- The solution is to refactor the classes so that each class has a distinct and coherent set of responsibilities.

<br><br>

# 2. When is interface duplication OK?
- The important thing is that each new method should contribute significant functionality.
  - Pass-through methods are bad because they contribute no new functionality.
- One example where it's useful for a method to call another method with the same signature is <strong>dispatcher</strong>.

<br><br>

# 3. Decorators
- The decorator design pattern (also known as a "wrapper") is one that encourages API duplication across layers.
- The motivation for decorators is to separate special-purpose extensions of a class from a more generic core.
  - However, decorator classes tend to be shallow.
- Before creating a decorator class, consider alternatives such as the following
  - Could you add the new functionality directly to the underlying class, rather than creating a decorator class?
  - If the new functionality is specialized for a particular use case, would it make sense to merge it with the use case, rather than creating a seperate class?
  - Could you merge the new functionality with an existing decorator, rather than creating a new decorator?
  - Ask yourself whether the new functionality really needs to wrap the existing functionality.

<br><br>

# 4. Interface versus implementation
- "Different layer, different abstraction" rule is that the interface of a class should normally be different from its implementation.
  - The representations used internally should be different fro mthe abstractions that appear in the interface.

<br><br>

# 5. Pass-through varaibles
- A pass-through variable, which is a variable that is passed down through <strong>a long chain of methods</strong>.
- Eliminating pass-through variables can be challenging.
  - It can require changes to every method in the call chain.
- Another approach is to store the information in a global variable but it almost always create other problems.
  - For example, global variables make it impossible to create two independent instances of the same system in the same process.
- The solution the book use most is to introduce a <strong>context object</strong>.
  - There is one context object per instance of the system.
  - The context allows multiple instances of the system to coexist in a single process, each with its own context.
- To keep the context from becoming a pass-through variable, store a reference to it in the system's major objects, so it appears as an explicit argument only in constructors.
- The context object unifies the handling of all system-global information and eliminates the need for the constructor and destructor for the context.
- Contexts are far from and ideal solution. The variables stored in a context have most of the disadvantages of global variables.
  - The best way to avoid problems is for variables in a context to be immutable.
  - Unfortunately, the author hasn't found a better solution than context objects.