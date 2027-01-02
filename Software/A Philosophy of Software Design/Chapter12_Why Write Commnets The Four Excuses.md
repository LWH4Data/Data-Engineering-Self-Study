# 0. Overview
- The process of writing comments, if done correctly, will actually improve a system's design.

<br><br>

# 1. Good code is self-documenting
- There is still a significant amount of design information that can't be represented in code.
- For large systems it isn't practical for users to read the code to learn the behavior.
- If users must read the code of a method in order to use it, then there is no abstraction: all of the complexity of the method is exposed.
- Comment makes them less precise than code, but it provides more expressive power, so we can create simple, intuitive descriptions.

<br><br>

# 2. I don't have time to write comments
- Software projects are almost always under time pressure, and there will always be things that seem higher priority than writing comments.
  - Thus, if you allow documentation to be de-prioritized, you'll end up with no documentation.
- Good comments make a huge difference in the maintainability of software, so the effort spent on then will pay for itself quickly
  - Writing comments needn't take a lot of time.
- Furthermore, many of the most important comments are those related to abstractions, such as the top-level documentation for classes and methods.

<br><br>

# 3. Comments get out of date and become misleading
- Keeping documentation up-to-date does not require an enormous effort. 
  - Large changes to the documentation are only required if there have been large changes to the code, and the code changes will take more time than the documentation changes.

<br><br>

# 4. All the comments I have seen are worthless
- The next chapters will lay out a framework for how to write good documentation and maintain it over time.

<br><br>

# 5. Benefits of well-written comments
- The overall idea behind comments it to capture information that was in the mind of the designer but couldn't be represented in the code.
- Documentation can reduce cognitive load by providing developers with the information they need to make changes and by making it easy for developers to ignore information that is irrelevant.


<br><br>

# 6. A different opinion: comments are failure
- The book agree that software design can reduce the need for comments.
  - But comments do not represent failures.
- One of the purposes of comments is to make it unnecessary to read the code.
- Martin takes the opposite tack: he advocates replacing comments with code.
  - Instead of writing a comment to explain what is happening in a block of code in a method, Martin suggests pulling that block out into a seperate method (with no comments) and using the name of the method as a replacement for the comment.
- Well-written comments are not failures. They increase the value of code and serve a fundamental role in defining abstractions and managing system complexity.