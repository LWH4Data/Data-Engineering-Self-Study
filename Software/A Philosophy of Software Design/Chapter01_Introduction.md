# 0. Outline
- Complexity will still increase over time, in spite of our best efforts, but simpler designs allow us to build larger and modre powerful systems before complexity becomes overwhelming.
- There are two general approaches to fighting complexity.
  - The first approach is to <strong>eliminate complexity</strong> by making code simpler and more obvious
  - The second approach to complexity is to encapsulate it, so that programmers can work on a system without being exposed to all of its complexity at once. This approach is called <strong>modular design</strong>.
    - modules are independent of each other, so programmers can work without having to understand the details of otehr modules.
- Software design is a continuous process that spans the entire lifecycle of a software system.
  - This makes software design different from the design of physical systems such as buildings, ships, or bridges.
- The waterfall model fixes the software design and rarely changes it. This makes software more complex.
  - Becuase of these issues, most software development projects today use an incremental approach such as agile development.
- Incremental development means continuous redesign.
  - As a software developer, we should always be on the lookout for oppertunities to improve the design of system.
  - We should plan on spending some fraction of our time on design improvement.
- This book is about how to use complexity to guide the design of software throughout its lifetime.
- This book has two overall goals. 
  - The first is to describe the nature of software complexity.
  - The second goal is to present techniques we can use during the software development process to minimize complexity.
- This book presents a collection of higher-level concepts that border on the philosophical, not definitive answers.

<br><br>

# 1. How to use this book
- One of the best ways to improve my design skills is to learn to recognize red flags.
  - The red flags are signs that a peice of code is probably more complicated than it needs to be.
- The most important ones are summarized at the back of this book.
  - Red flags
  - Stop and look for an alternate design that eliminates the problem.
    - Maybe I should try many alternative designs before I find one that eliminates the red flag.
- When applying the ideas this book, it's important to use moderation and descretion.
  - Beautiful designs reflect a balance between competing ideas and approaches.
- Almost all of the examples in this book are in Java and C++.
  - However, the ideas apply in other domains as well.
  - The important thing is that we can apply this discussion to modules in C and to other modules, such as subsystems or network services. (Not only object-oriented language).