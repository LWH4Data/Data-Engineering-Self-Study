# 1. Information hiding
- The knowledge is embedded in the module's implementation but dose not in appear in its interface, so it is not visible to other modules.
- The hidden information includes data structures and algorithms related to the mechanism.
- Information hiding reduces complexity in two ways.
  - First, this reduces the cognitive load on developers who use the module.
  - Second, information hiding makes it easier to evolve the system.
    - Design change related to that information will affect only the one module.
- WHen designing a new module, I should think carefully about what information can be hidden in that module.
  - If I can hide more information, I should also be able to simplify the module's interface, and this makes the module deeper.
- Hiding variables and methods in a class by declaring them <strong>private</strong> isn't the same thing as information hiding.
  - prviate can help this, but it's items can still be exposed through public methods such as getter and setter methods.
- The best form of information hiding is when information is <strong>totally hidden within a module</strong>, so that it is irrelevant and invisible to users.
  - <strong>Partial information hiding</strong> also have value.
    - If few users need some information, I can make it partial information hiding. It is better than that information is visible every users.

<br><br>

# 2. Information leakage
- Information leakage occurs when a design decision is reflected in multiple modules.
  - This creates a dependency between the modules.
  - Simpler interfaces tend to correlate with better information hiding.
- Information can be leaked even if it doesn't appear in a module's interface.
  - If two modules must share hidden knowledge, put it in one place; if that's impossible, make the dependency explicit and testable.
- <strong>Information leakage</strong> is one of the most important red flags in software design.
  - High level of sensitivity to information leakage.
  - Pull the information out of all of the affectd classes and create a new class that encapsulates just that information.

<br><br>

# 3. Temporal decomposition
- One common cause of information leakage is a design style the book call <strong>temporal decomposition</strong>.
  - For exmaple, both the file reading and file writing steps have knowledge about the file format, which results in information leakage.
    - The solution is to combine phases of the application.
- When designing modules, focus on the knowledge that's <strong>needed to perform</strong> each task, not the order in which tasks occur.

<br><br>

# 4. Example: HTTP server
- The students in the course were asked to implement one or more classes to make it easy for Web servers to receive incoming HTTP requests and send responses.

<br><br>

# 5. Example: too many classes
- The most common mistakes made by students was to divide their code into a large number of shallow clases, which led to information leakage between the classes.
- Information hiding can often be improved by making a class slightly larger.

<br><br>

# 6. Example: HTTP parameter handling
- Good information hiding
  - Merges parameters from the request line and the body (callers don't need to know where they came from)
  - Decodes URL-encoded values before returning them
- Shallow interface: `getParams()`
  - Returns the internal Map directly → the internal representation becomes part of the interface
  - Changing the internal structure forces changes in every caller
  - Callers must do the lookup, type conversion and null handling themselves
  - Creates a hidden rule: "don't modify the returned Map"
- Deeper interface: `getParameter(name)`, `getIntParameter(name)`
  - Callers ask for exactly what they want (a single value)
  - Lookup, conversion and error handling happen inside the module
  - The internal structure can change without affecting callers
- Key point: don't return internal data structures; provide methods that ask for what the caller actually needs

<br><br>

# 7. Example: defualts in HTTP responses
- The best features are the ones I get without even knowing the information exist.
- Overexposure. If the API for a commonly used feature forces users to learn about other features that are rarely used, this increases the cognitive load on users who don't need the rarely used features.

<br><br>

# 8. Information hiding within a class
- Try to design the private methods within a class so that each method encapsulates some information or capability and hids it from the rest of the class
- Try to minimize the number of places where each instance variable is used.

<br><br>

# 9. Taking it too far
- If the information is needed outside the module, then I must not hide it.
- As a software designer, my goal should be to minimize the amount of information needed outside a module.