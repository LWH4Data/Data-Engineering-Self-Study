# 1. Why exceptions add complexity
- The book use the term exception to refer to <strong>any uncommon condition</strong> that alters the normal flow of control in a program.
- An exception disrupts the normal flow of the code; it usually means that something didn't work as expected and an operation cannot be complicated.
- When an exception occurs, the programmer can deal with it in two ways.
  - The first approach is to move forward and complete the work in progress in spite of the exception.
  - The second approach is to abort the operation in progress and report the exception upwards.
- Exception handling code creates opportunities for more exceptions.
  - Exceptions occurring during recovery are often more subtle and complex than the primary exceptions.
- Language support for exception tends to be verbose and clunky, which makes exception handling code hard to read.
- It's difficult to ensure that exception handling code really works.
- Because error-handling code runs rarely and is hard to test, it is often where small faults turn into catastrophic failures, so it is better to design exceptions away than to add more handlers.

<br><br>

# 2. Too many exceptions
- Programmers exacerbate the problems related to exception handling by defining unnecessary exceptions.
  - This leads to over-defensive style.
- It's tempting to use exceptions to avoid dealing with difficult situations: rather than figuring out a clean way to handle it, just throw an exception and punt the problem to the caller.
- Classes with lots of exceptions have complex interfaces, and they are shallower than classes with fewer exceptions.
- The best way to reduce the complexity damage caused by exception handling is to reduce the number of places where exceptions have to be handled

<br><br>

# 3. Define errors out of existence
- The best way to eliminate exception handling complexity is to define your APIs so that there are no exceptions to handle: define errors out of existence.

<br><br>

# 4. Example: file deletion in Windows
- Windows refuses to delete a file that is open in a process, which forces users to find and kill that process or even reboot.
- Unix defines errors out of existence by redefining deletion: it removes the file name immediately but frees the data only after every process has closed the file.
  - For example, the delete call succeeds even if the file is in use, and processes already using the file can keep reading and writing it without errors.
- Deleting immediately and disabling open handles would only create new errors for other processes, so delaying the deletion is simpler for both developers and users.

<br><br>

# 5. Example: Java substring method
-  Java's `substring` throws `IndexOutOfBoundsException` when an index is out of range, so callers must clamp the indexes themselves.
  - For example, a one-line call can grow into 5–10 lines of index checks.
- Defining the method as "return the characters (if any) whose index is in the range" removes the exception and makes the method deeper.
  - For example, Python returns an empty result for out-of-range list slices instead of raising an error.
- Throwing errors may catch some bugs, but the extra complexity causes others, so the best way to reduce bugs is to make software simpler.

<br><br>

# 6. Mask exception
- The second technique for reducing the number of places where exceptions must be handled is <strong>exception masking</strong>.
- With exception masking, an exceptional condition is detected and handled at a low level in the system.
  - Higher levels of software need not be aware of the condition.
  - Exception masking is particularly common in distributed systems.
- Exception masking handles an error at a low level so higher levels never see it, and it is common in distributed systems.
  - For example, TCP resends dropped packets internally, so clients are unaware of the loss.
- NFS masks server failures by retrying until the server recovers, so applications simply hang instead of receiving exceptions.
  - For example, reporting the errors would force every application to handle them, and since they could do little, they would abort and collapse the user's environment.
- Exception masking makes classes deeper and is an example of pulling complexity downward, though it doesn't work in every situation.

<br><br>

# 7. Exception aggregation
- The third technique for reducing complexity related to exceptions is <strong>exception aggregation</strong>.
  - The idea behind exception aggregation is to handle many exceptions with a <strong>single piece of code</strong>.
- Exception aggregation handles many exceptions with a single piece of code at a higher level, instead of handling each one where it occurs.
  - For example, in a web server, each handler lets a missing-parameter exception propagate, and the top-level dispatcher catches it once and sends an error response.
  - For example, RAMCloud handles various rare errors through its existing crash recovery mechanism instead of writing separate recovery code for each.
- Intermediate layers simply let the exceptions pass through, and only the one place that can handle them meaningfully does so.
- Both masking and aggregation reduce the number of places where exceptions must be handled; masking handles them low, aggregation handles them high.

<br><br>

# 8. Just crash?
- The fourth technique for reducing complexity related to exception handling is to crash the applicatin.
  - The simplest thing to do in response to these errors is to print diagnotic information and then abort the application.
- Some errors are not worth handling, so it is simpler to print a diagnostic and crash the application.
  - For example, out-of-memory errors are rare and hard to recover from, so a wrapper around `malloc` can abort on failure instead of making every caller check for `NULL`.
- Handling code for rare errors is seldom executed and tested, so it often hides bugs.
- Whether crashing is acceptable depends on the application's purpose.
  - For example, a replicated storage system must not crash on an I/O error, because recovering lost data from replicas is its core job.

<br><br>

# 9. Taking it too far
- Things that are not important should be hidden, and the more of them the better. 
  - But when something is important, it must be exposed.