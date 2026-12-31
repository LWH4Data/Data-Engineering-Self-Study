# 0. Overview
- It is more important for a module to have a simple interface than a simple implementation.
  - For example, if a class throws an exception, every caller of the class will have to deal with it.
  -  If a class exports configuration parameters, every system administrator in every installation will have to learn how to set them.

<br><br>

# 1. Example: editor text class
- For example, if a text class only works with whole lines, the UI has to split and join lines for every edit.
- If the class accepts arbitrary character ranges instead, the UI simply passes a start and an end position.
- The class becomes harder to implement, but the complexity stays in one place and the overall system gets simpler.

<br><br>

# 2. Example: configuration parameters
- Configuration parameters are an example of moving complexity upwards instead of down.
- Configuration parameters also provide an easy excuse to avoid dealing with important issues and pass them on to someone else.
  - Configuration parameters can result in better performance across a broader variety of domains.
- Before exporting a configuration parameter, ask yourself: <strong>"will users(or higher-level modules) be able to determine a better value than we can determine here?"</strong>
- Ideally, each module should solve a problem completely.

<br><br>

# 3. Taking it too far (Check all).
- The complexity being pulled down is closely related to the class's existing functionality.
- Pulling the complexity down will result in simplifications elsewhere in the application.
- Pulling the complexity down simplifies the class's interface.