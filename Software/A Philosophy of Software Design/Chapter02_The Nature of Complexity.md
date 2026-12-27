# 0. The Nature of Complexity.
- This chapter lays out some basic assumptions that provide a foundation for the rest of the book.

<br><br>

# 1. Complexity defined
- Complexity is anything related to the structure of a software system that makes it hard to understand and modify the system.
- Complexity is determined by the activities that are most common.
  - If a system has a few parts that are very complicated, but <strong>those parts almost never need to be touched</strong>, then they don't have much impact on the overall complexity of the system.
  - The formula for complexity is as follows.
    - $C$: Complexity of system.
    - $c_p$: Complexity of each part
    - $t_p$: The time developers spend working on that part.

$$C=\sum_pc_pt_p$$

- <strong>Isolating</strong> complexity in a place where it will never be seen is as good as eliminating the complexity entirely.
- Complexity is more apparent to readers.
  - The job as a developer is not just to create code that I can work easily, but to create code that others can also work with easily
  - Maybe I think I need independent review agent.

<br><br>

# 2. Symptoms of complexity
- <strong>Change amplification.</strong>
  - A seemingly simple change requires code modifications in many different places.
  - One of the goals of good design is to reduce the amount of code that is affected by each design decision,so design changes don't require very many code modifications.
- <strong>Cognitive load.</strong>
  - Cognitive load refers to how much a developer needs to know in order to complete a task.
  - Sometimes an approach that requires more lines of code is actually simpler, becuase it reduces cognitive load.
- <strong>Unknown unknowns</strong>
  - Unknown unknowns mean that it is not obvious which pieces of code must be modified to complete a task, or what information a developer must have to carry out the successfully.
- Of the three manifestations of complexity, unknown unknowns are the worst.
  - Becuase I won't find out about it unitl bugs appear the change has been comleted.
  - The only way to be certain is to read every line of code in the system, which is impossible for systems of any size.
    - Even this may not be sufficient, becuase a change may depend on a subtle design decision that was never documented.
- One of the most important goals of good design is for a system to be <strong>obvious</strong>.

<br><br>

# 3. Causes of complexity
- Complexity is caused by two things: <strong>dependencies</strong> and <strong>obscurity</strong>.
- A dependency exists when a given piece of code cannot be understood and modified in isolation.
  - The code relates in some way to other code, and the other code must be considered and/or modified if the given code is changed.
  - The signature of a method creates a dependency between the implementation of that method and the code that invokes.
- <strong>Dependencies</strong> are  a fundamental part of software and can't be completely eliminated.
  - One of the goals of software design is to <strong>reduce</strong> the number of dependencies and to make the dependencies that remain as <strong>simple and obvious</strong> as possible.
  - Compilers help to manage API dependencies: if the name of the shared variable changes, compilation errors will occur in any code that still uses the old name.
- <strong>Obscurity</strong> occurs when important information is not obvious.
  - For example, variable names might be too generic, or the documentation for a variable might not specify its units.
  - Obscurity is often associated with dependencies, where it is not obvious that a dependency exists.
  - Inconsistency is also a major contributor to obscurity
    - it won't be obvious to developers which of these purposes a particular variable serves.
  - In many cases, obscurity comes about because of inadequate documentation.
  - The best way to reduce obscurity is by simplifying the system design.
- Dependencies lead to change amplification and a high cognitive load.
  - Obscurity creates unknown unknowns, and also contributes to cognitive load.

<br><br>

# 4. Complexity is incremental
- Complexity isn't caused by a single error; it accumulates in lots of small chunks.
- In order to slow the growth of complexity, I must adopt a "zero tolerance" philosophy(Chapter 3).