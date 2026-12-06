# Expected Result — Task 18: Fluent Waits
- FluentWait polls at the configured interval until the expected condition is met, ignoring the configured exceptions (e.g. NoSuchElementException) during polling.
- The method succeeds once the element/condition appears; total wait time stays within the max timeout. A never-occurring condition raises TimeoutException.
