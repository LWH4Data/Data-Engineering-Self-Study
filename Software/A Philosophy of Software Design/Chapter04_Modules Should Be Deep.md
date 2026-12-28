# 1. Modular design
- In modular design, a software system is <strong>decomposed</strong> into a collection of <strong>modules</strong> that are relatively.
  - Modules can take many forms, such as classes, subsystems, or services.
  - In an ideal world, each module would be completely independent of the others.
- Unfortunately, ideal module is not achieveable.
  - Moduels must work together by calling each other's functions or methods.
  - There will be dependencies between the modules.
- The goal of modular design is to <strong>minimize the dependencies</strong> between moduels.
- In order to identify and manage dependencies, we think of each module in two parts: an <strong>interface</strong> and an <strong>implementation</strong>.
  - The interface consists of everything that a developer working in a different module <strong>must know</strong> in order to use the given module.
  - Typically interface describes what the module does <strong>but not how it does it</strong>.
  - The implementation consists of the <strong>code</strong> that carries out the <strong>promises made by the interface</strong>.
- A developer working in a particular module must understand the <strong>interface</strong> and <strong>implementation</strong> of the module.
  - Plus <strong>the interface of any other modules</strong> invoked by the given module.
  - A developer should not <strong>need to understand the implementations</strong> of modules other than the one he or she is working on.
- A module is any unit of code that has an interface and an implementation.
  - Each class in an object-oriented programming language.
  - Methods within a class, or functions in a language.
  - Higher-level subsystems.
    - kernel calls or HTTP requests.
- The best modules are those whose <strong>interfaces are much simpler than their implementations</strong>.
  - A simple interface minimizes the complexity that a module imposes on the rest of the system.
  - If a module's interface is much simpler than its implementation, there will be many aspects of the module that can be changed <strong>without affecting other modules</strong>.

<br><br>

# 2. What's in an interface?
- The interface to module contains two kinds of information: formal and informal
  - The formal parts of an interface are specified explicitly in the <strong>code</strong>, and some of these can be checked for correctness by the <strong>programming language</strong>.
  - The formal interfalce for a class consists of the signature of its <strong>public methods</strong>, plus the <strong>names</strong> and <strong>types</strong> of any public variables.
  - Each interface also includes informal elements that are <strong>not specified</strong> in a way that can be understood by the programming language.
  - The informal aspects of an interface can only be described using <strong>comments</strong>.
- For most interfaces the informal aspects are larger and more complex than the formal aspects.
- One of the benefits of a clearly specified interface is that it indicates exactly what developers need to know in order to use the associated module.
  - This helps to eliminate the "unknown unknowns" problem.

<br><br>

# 3. Abstractions
- An <strong>abstraction</strong> is a simplified view of an entity, which omits unimportant details.
- In modular programming, each module provides an abstraction in form of its interface.
  - The details of the implementation are unimportant from the standpoint of the module's abration, so they are omitted from the interface.
- In the definition of abstraction, the word "unimportant" is crucial.
- An abstraction can go wrong in two ways.
  - First, it can include details that are not really important. It increases the cognitive load on developers using abstraction.
  - Second, error is when an abstraction omits details tahta really important. This results in obscurity.
    - An abstraction that omits important details is a <strong>false abstraction</strong>.
- The key to designing abstractions is to <strong>understand what is important</strong>, and to look for designs that <strong>minimize the amount of that is important</strong>.

<br><br>

# 4. Deep modules
- The best modules are that provide powerful functionality yet have simple interface. The book use the term deep to describe such modules.
  - A deep module is a good abstraction because only a samll fraction of its internal complexity is visible to its users.
- Module depth is a way of thinking about cost versus benefit.
  - The benefit provided by a module is its <strong>functionality</strong>.
  -  The cost of a module(in terms of system complexity) is its <strong>interface</strong>.
  -  For example, deep modules such as Unix I/O and garbage collectors provide powerful abstractions because they easy to use, yet they hide significant implementation complexity.

<br><br>

# 5. Shallow modules
- A shallow module is one whose interface is relatively complex in comparison to the functionality that it provides.
  - Shallow classes are sometimes unavoidable and they can still be useful, but they don't provide much leverage against complexity.

<br><br>

# 6. Classitis
- The extreme of the "classes should be small" approach is a syndrome the book call <strong>classitis</strong>.
  - Classitis may result in classes that are individually simple, but it increases the complexity of the overall system.
  - Small classes also result in a verbose programming style, due to the boilerplate required for each class.

<br><br>

# 7. Examples: Java and Unix I/O
- The book uses Java as an example.
- Interfaces should be designed to make the common case as simple as possible.