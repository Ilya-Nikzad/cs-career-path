# Lesson Nested & Advanced Loops


##  Core Idea
Sometimes one loop isn't enough to represent a problem. You may need to repeat an operation inside another repetition, keep a loop running until a condition changes,

or determine whether a loop finished normally or stopped early.

---

## 1. Nested Loops

A nested loop is a loop placed inside another loop.

```
for friend in range(1, 3):       # Outer loop
    for apple in range(1, 4):    # Inner loop
        print("Friend", friend, "gets apple", apple)
```
How it works

The outer loop controls friend. For each friend, the inner loop runs through all the apple numbers (1, 2, and 3).

When are nested loops useful?
They are useful when a task naturally contains two dimensions of repetition.

Examples include:
- giving several apples to each friend
- checking every subject for each student
- examining every seat in each row
- processing every item for each day
- checking every product at each store

Rule of Nested Loops

The outer loop runs once, then the inner loop runs until it finishes all its repetitions. After the inner loop finishes,

the outer loop moves to its next round, and the inner loop starts again from the beginning.

This continues until the outer loop finishes all its repetitions.

Remember: The outer loop chooses the friend, and the inner loop completes all the apples for that friend,
- before moving to the next one.

---
2. Infinite Loops

An infinite loop is a loop that continues indefinitely unless something external or internal stops it.

```
while True:
    print("Checking system")
```
How it works
1. Python checks the condition True.
2. Because True is always true, Python enters the loop.
3. It prints Checking system.
4. Python goes back to the condition True.
5. The condition is still true, so it prints Checking system again.
6. This repeats forever until the program is interrupted or stopped.

For example, a simple menu might keep appearing until the user selects an exit option.
```
while True:
    choice = input("Enter Q to quit: ")

    if choice == "Q":
        break
```
The loop continues accepting input until the exit condition is met.

Accidental infinite loops

An infinite loop can also happen when a loop's condition never becomes false.

```
number = 1

while number <= 5:
    print(number)
```
The value of number never changes. The condition stays true, so the loop doesn't finish naturally.

How to reason about loop termination

Whenever you examine a while loop, ask:
- What makes its condition false?
- Does the loop change anything that affects that condition?
- Can the loop reach its stopping point?
- Could a continue skip the operation needed to make progress?
- Is there an intentional exit condition?

An intentional infinite loop often uses break to provide a controlled exit.
```
attempts = 0

while True:
    attempts += 1
    print(attempts)

    if attempts == 3:
        break
```

Even though the loop condition is always true, the program can still stop when it reaches a stopping instruction, such as break.

In simple words: An infinite loop is not always a mistake. It is only a problem when it runs unexpectedly,

wastes computer resources, or stops the program from doing other useful work.

---
## 3. Loop else

Python allows else to be attached to a for or while loop.

This behavior is unusual because loop else does not mean exactly the same thing as an if statement's else.

The key rule is:

A loop's else block runs when the loop finishes normally, but not when it exits through break.

```
for number in range(3):
    print(number)
else:
    print("Loop completed")
```
```
OUTPUT:
0
1
2
Loop completed
```
The loop reaches the end of its range without encountering break, so its else block runs.

With break 
```
for number in range(5):
    if number == 2:
        break
    print(number)
else:
    print("Loop completed")
```
```
OUTPUT:
0
1
```
The else block print doesn't appear because break terminated the loop early.

---
## Important Rules
- A nested loop runs inside another loop; the inner loop repeats for each outer iteration.
- Nested loops can produce many operations. If the outer loop runs 4 times and the inner loop runs 5 times, the inner operation runs 20 times.
- break and continue affect the nearest enclosing loop.
- An infinite loop continues until an exit mechanism stops it or the program is interrupted.
- A while loop needs a condition that can eventually become false if it is intended to finish naturally.
- A loop's else runs when the loop finishes without executing break.
- continue does not prevent a loop's else from running.
- A loop's else also runs when a for loop has no items to process.
- Loop else is particularly useful for distinguishing a completed search with no match from a search that found a match and stopped early.