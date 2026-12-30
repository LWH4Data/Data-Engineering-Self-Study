# 1. Make classes somewhat general-purpose
- The sweet spot is to implement new modules in a <strong>somewhat general-purpose</strong> fashion.
  - The module's functionality should reflect your current needs, but its interface should not.
  - The interface should be general enough to support multiple uses.
- The word "somewhat" is important: don't get carried away and build something so general-purpose that it is difficult to use for your current needs.

<br><br>

# 2. Example: storing text for an editor
- Special-purpose design
  - Methods mirror UI features: `backspace(cursor)`, `delete(cursor)`, `deleteSelection(selection)`
  - Every new UI feature adds a new method (e.g., `deleteWord()`, `deleteLine()`)
  - The text class must know UI concepts like cursors and selections → information leakage
- Somewhat general-purpose design
  - Only core operations: `insert(position, text)`, `delete(start, end)`
  - UI features are built by combining them (e.g., backspace = `delete(cursor.prev(), cursor)`)
  - Fewer methods, each doing more → a deeper module
  - The text class doesn't need to know about the UI
- Too general-purpose design
  - e.g., `apply(ops, mergeStrategy, undoPolicy, conflictResolver)` for imagined future needs
  - Hard to use for today's simple tasks

<br><br>

# 3. A more general-purpose API
- A better approach is to make the text class more generic. 
  - Its API should be defined only in terms of basic text features, without reflecting the higher-level operations that will be implemented with it.
- With the general-purpose text API, the code to implement user interface functions such as delete and backspace is a bit longer than with the original approach using a specialized text API.
- A text class implemented with the general-purpose interface could potentially be used for other purposes besides an interactive editor.

<br><br>

# 4. Generality leads to better information hiding
- The text class need not be aware of specifics of the user interface.
  - Details are encapsulated in the user interface class.
- New user interface also reduces cognitive load.
  - A developer working on the user interface only needs to learn a few simple methods, which can be resued for a variety of purposes.
- One of the most important elements of software design is dtermining <strong>who needs to know what, and when</strong>.
  - Hiding this information behind an interface just creates obscurity.

<br><br>

# 5. Questions to ask yourself
- What is the simple interface that will cover all my current needs?
- In how many situations will this method be used?
- Is this API easy to use for my current needs?

<br><br>

# 6. Push specialization upwards (and downwards!)
- Specialized code should be cleanly separated from general-purpose code.
  - This can be done by pushing the specialized code either <strong>up or down in the software stack</strong>.
- One way to separate specialized code is to push it upwards. 
  - The top-level classes of an application, which provide specific feature, will necessarily be specialized for those features.
- Sometimes the best approach is to push specialization downwards.
  - For each different device, a device driver module implements the general-purpose interface using the specialized features of the particular device.

<br><br>

# 7. Example: editor undo mechanism
- Separate the general-purpose part of a mechanism from its special-purpose parts.
- The general-purpose class manages and runs actions without knowing what they do.
- Each special-purpose class knows how to undo and redo only one kind of action.
- Higher-level code decides how actions are grouped.
- New kinds of actions can then be added without changing the general-purpose class.
- Mixing the two leaks information between modules and adds unnecessary methods.
- Special-purpose code for one mechanism can still live with the general-purpose code of another when they are closely related.

<br><br>

# 8. Eliminate special cases in code
- The best way to do this it by designing the normal case in a way that automatically handles the edge conditions without any extra code.
- The selection handling code can be simplified by eliminating the "no selection" special case, so that the selection always exists.
  - It can be represented internally with an empty selection, whose starting and ending.