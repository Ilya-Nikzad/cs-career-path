# Chapter 1: Introduction to Computers and Programming
---

## Topic 1: Introduction
Computer: An electronic device that performs tasks according to instructions provided by programs.
- Computers are used in education, business, medicine, entertainment, communication, and many other fields.
- Computers can perform different tasks because they are programmable.
- Program: A set of instructions that a computer follows to perform a task.
- Software: Programs that make computers useful.
- Programmer (Software Developer): A person with the skills to design, create, and test computer programs.
- Computer Programming: The process of creating instructions that tell computers what to do.

---
## Topic 2: Hardware
Hardware: The physical devices and components that make up a computer.

A typical computer system has five major components:
```
1. Central Processing Unit (CPU)
2. Main Memory (RAM)
3. Secondary Storage Devices
4. Input Devices
5. Output Devices
```
### 1: Central Processing Unit (CPU)

The CPU, also called the processor, executes program instructions.
- Performs calculations and basic operations.
- Reads and moves data in memory.
- Compares values.
- Executes instructions provided by programs.
- Modern CPUs are small chips called microprocessors.

The CPU is essential because a computer cannot execute software without it.

### 2: Main Memory (RAM)

Main memory, commonly called Random-Access Memory (RAM), is the computer's temporary working area.
- Stores programs while they are running.
- Stores data being processed by programs.
- Allows the CPU to access data quickly.
- RAM is volatile, meaning its contents are erased when power is turned off.

Read-Only Memory (ROM):
- Stores information that the computer can read but cannot normally modify.
- Is nonvolatile, meaning its contents remain when power is turned off.
- Typically stores important system programs, such as the startup program.

### 3: Secondary Storage Devices
Secondary storage: Stores programs and data for long periods, even when the computer is turned off.
- Programs are stored here and loaded into RAM when needed.
- Important files and records are saved here.
Common Storage Devices
```
1. Hard Disk Drive (HDD): Stores data using magnetic encoding on circular disks.

2. Solid State Drive (SSD): Uses solid-state memory, has no moving parts, and is faster than traditional disk drives.

3. External Drive: Connects through a communication port; useful for backups and transferring data.

4. USB Drive: Uses flash memory to store and transfer data. Also called a memory stick or flash drive.

5. Cloud Storage: Stores data on remote servers accessed through the Internet or a private network.

```
Magnetic Storage: A technology that stores data using magnetic patterns on disks. Used in HDDs.

Memory Chip: A small electronic component that stores data electronically. Used in SSD, USB drives, and memory cards.

Cloud storage allows users to access data from different devices and locations with a network connection.

It can also provide data backups.

### 4: Input Devices

Input: Data collected from people or other devices.

Input device: A component that collects data and sends it to the computer.

```
- Keyboard
- Mouse
- Touchscreen
- Scanner
- Microphone
- Digital camera

```
Disk drives and optical drives can also function as input devices because they retrieve programs and data.


### 5: Output Devices

Output: Data produced by a computer for people or other devices.

Output device: A component that formats and presents computer-generated data.

```
- Monitor
- Printer
```
Disk drives can also function as output devices because they receive data for storage. Like when we save the data

---
## Topic 3: How Computers Store Data

Core concept: All data stored in a computer is converted into sequences of binary digits (0s and 1s).

### 1: What Is Binary?
- Binary is a number system that uses only two digits: 0 and 1.
- It is also called the Base-2 Number System.
- Computers use binary to represent and process information. 

Important:
- 0 = Off
- 1 = On

Bits and Bytes
```
Term	Meaning
1 bit	One binary digit (0 or 1)
1 byte	8 bits
8 bits	256 possible combinations
1 byte	Represents decimal values from 0 to 255
```
Important rules:
- 8 bits can produce 256 different combinations.
- The minimum value of one byte is 0.
- The maximum value of one byte is 255.

### 2: Binary Position Values
Every binary digit has a position value.

Rules:
1. Start counting positions from the right.
2. The rightmost position has a value of 1.
3. Double the value for every position moving to the left.
4. Each position represents a power of 2.
```
Binary:          0    1    1    0    0    1    0    1
Position:        8    7    6    5    4    3    2    1
Exponent:        2⁷   2⁶   2⁵   2⁴   2³   2²   2¹   2⁰
Position Value: 128   64   32   16   8    4    2    1
```
why exponent starts from zero?

According to the rules of mathematics, any non-zero number raised to the power of zero equals 1 (2⁰ = 1).

If we didn't use the zero exponent, the first column would start at 2 (2¹), 

and we would never be able to represent the number 1.

Why does the position start at one?

Because "position 1" is simply a human counting convention used to name the first column, not a mathematical value.

### 3: Binary to Decimal Conversion Rules
Follow these steps to convert a binary number into a decimal number.
1. Write down the binary number.
2. Write the position values underneath each binary digit.
3. Check each binary digit.
4. If the digit is 1, keep its position value.
5. If the digit is 0, replace its position value with 0.
6. Add all the remaining values.
7. The total is your decimal answer.

Like:
```
Binary:           0    1    1    0    0    1    0    1
Position Value:  128  64   32   16    8    4    2    1
Calculation: 64 + 32 + 4 + 1 = 101
```
Storage Capacity
- One byte (8 bits): Can represent unsigned integers from 0 to 255.
- Two bytes (16 bits): Can represent unsigned integers from 0 to 65,535.
- Larger integers: Require more bits (and potentially more bytes) to represent them.

### 4: Storing Characters
Computers store characters by converting them into numeric codes, which are then stored in binary.

ASCII (American Standard Code for Information Interchange):
- A character-encoding scheme containing 128 numeric codes.
- Represents English letters, punctuation marks, and other characters.
- Example: Uppercase A has ASCII code 65.

Unicode:
- An extensive character-encoding scheme.
- Compatible with ASCII.
- Supports characters from many of the world's languages.
- Increasingly becoming the standard character set used in the computer industry.

### 5: Advanced Number Storage
Core concept: Different types of numbers require special encoding techniques to be stored in binary.

```
Negative numbers (e.g., −5): Two's complement.
Real numbers (e.g., 3.14159): Floating-point notation.
```
- Two's complement: Stores negative integers.
- Floating-point notation: Stores real numbers with decimal or fractional parts.

### 6: Other Types of Digital Data
- Digital data: Information stored in binary (0s and 1s).
- Digital device: A device that processes binary data.

Examples:
- Images: Made up of tiny colored dots called pixels. Each pixel's color is stored as a binary code.
- Music: Divided into small pieces called samples. Each sample is converted into a binary number.

Important: More samples per second produce sound that more closely resembles the original music.

CD-quality audio uses more than 44,000 samples per second.

---
## Topic 4: How a Program Works

### 1: CPU Operations
The CPU performs basic operations, including:
- Reading data from memory.
- Adding, subtracting, multiplying, and dividing numbers.
- Moving data between memory locations.
- Comparing values.

The CPU does not perform tasks independently. It follows instructions provided by programs.

Machine Language:
- The only language directly understood by the CPU.
- Instructions are written in binary (0s and 1s).
- Each CPU has an instruction set containing all the instructions it can execute.
- Different CPU brands may have different instruction sets.

### 2: Program Execution
Programs are normally stored on secondary storage devices.

To execute a program:
1. The program is copied from secondary storage into RAM.
2. The CPU executes the program from RAM.

### 3: Fetch-Decode-Execute Cycle
Core concept: The CPU repeatedly performs three steps to process each instruction.
1. Fetch: Retrieves the next instruction from memory.
2. Decode: Determines what operation the instruction requires.
3. Execute: Performs the required operation.
Remember: This continuous process is called the Fetch-Decode-Execute Cycle.

### 4: Assembly Language
Core concept: Assembly language is a low-level programming language that uses short words called mnemonics instead of binary instructions.

Examples of Mnemonics:
- add: Adds numbers.
- mul: Multiplies numbers.
- mov: Moves a value to a location.

Important:
- Easier to read than machine language.
- Requires knowledge of CPU operations.
- Different CPU brands typically have different assembly languages.
- Cannot be executed directly by the CPU.
Assembler: A program that translates assembly language into machine language.

### 5: High-Level Languages
Core concept: A high-level programming language allows programmers to create complex programs without needing detailed knowledge of CPU operations.

Advantages:
- Uses easy-to-understand words and instructions.
- Requires fewer instructions than assembly language.
- Allows programmers to focus on what their programs should do.

Examples of High-Level Programming Languages:
- Ada: Developed mainly for U.S. Department of Defense applications.
- BASIC: Designed for beginners to learn programming.
- FORTRAN: Designed for mathematical calculations; the first high-level programming language.
- COBOL: Designed for business applications.
- Pascal: Originally designed for teaching programming.
- C: Created in 1972 at Bell Laboratories.
- C++: Created in 1983; a powerful general-purpose language.
- C#: Microsoft's language for developing .NET applications.
- Java: Used for computer and Internet applications.
- JavaScript: Used in web pages; not related to Java.
- Python: General-purpose language used in business and academic applications.
- Ruby: General-purpose language popular for web server programs.
- Rust: Designed for high performance, memory safety, and concurrent execution.
- Visual Basic: Microsoft's language and development environment for Windows applications.

### 6: Elements of a High-Level Programming Language
- Keywords / Reserved Words: Words with predefined meanings that cannot be used for other purposes.
- Operators: Symbols that perform operations on data (e.g., + for addition).
- Syntax: Rules that determine how programming elements must be arranged and used.
- Statements: Individual instructions written using programming elements.
- Source Code: Instructions written by a programmer in a high-level language.
- Syntax Error: A programming mistake, such as a misspelled keyword, missing punctuation, or incorrect operator usage.
Important: Programming languages require correct syntax. Even one syntax error can prevent a program from executing.

### 7: Compilers and Interpreters
Core concept: High-level programs must be translated into machine language because the CPU only understands machine language.

1. Compiler
- Translates the entire program into a separate machine language program.
- Compilation and execution are separate processes.
- Produces a program that can run independently of the compiler.
- Compiled programs generally execute faster.
2. Interpreter
- Translates and executes instructions individually.
- Processes and executes each instruction immediately.
- Translation and execution happen together.
- Typically does not create a separate machine language program.
Key Difference:
- Compiler: Translates the whole program first, then executes it.
- Interpreter: Translates and executes instructions one at a time.

### 8: Integrated Development Environments (IDEs)
Core concept: IDE is a software package that combines tools for writing, translating, testing, and debugging programs.

Most IDEs include:
1. Code Editor: Used to write and edit code.
2. Compiler or Interpreter: Translates code into machine language or executes it.
3. Testing and Debugging Tools: Used to test programs and find errors.
Examples of IDEs:
- Microsoft Visual Studio
- Eclipse
- NetBeans
- Dev-C++
- jGRASP

---

## Topic 5: Types of Software
Software is divided into two major categories:
1. System Software
2. Application Software

### 1: System Software
Core concept: System software consists of programs that control or improve the basic operation of a computer.

Three Major Types:

1. Operating Systems (OS)
- Purpose: Control hardware, manage devices and storage, and allow other programs to run.
- Examples: Windows, macOS, iOS, Android, Linux.
2. Utility Programs
- Purpose: Perform specialized tasks that improve computer operation or protect data.
- Examples: Virus scanners, file compression, data backup.
3. Software Development Tools
- Purpose: Help programmers create, modify, and test software.
- Examples: Assemblers, compilers, interpreters.
Important:
- Operating System (OS): The most fundamental set of programs on a computer. 
- It manages hardware operations and provides an environment for other programs to run.

### 2: Application Software
Core concept: Application software consists of programs that help users perform everyday tasks.

Examples:
- Word processing programs.
- Spreadsheet programs.
- Email programs.
- Web browsers.
- Presentation programs.
- Computer games.

Main Difference:
- System Software: Manages and controls computer operations and supports the computer's basic functions.
- Examples: Operating systems and utility programs.

- Application Software: Helps users perform everyday tasks and makes computers useful.
- Examples: Word processors and web browsers.

---
## Lesson Summary
- Computer: A programmable electronic device that performs tasks using instructions.
- Program: A set of instructions followed by a computer.
- Hardware: Physical computer components.
- Five hardware components: CPU, main memory, secondary storage, input devices, and output devices.
- RAM: Volatile temporary memory used by running programs.
- ROM: Nonvolatile memory that stores important system programs.
- Secondary storage: Long-term storage for programs and data.
- Bit: A binary digit (0 or 1).
- Byte: Eight bits.
- Binary: A numbering system using 0s and 1s.
- ASCII: Character encoding with 128 numeric codes.
- Unicode: Extensive character encoding supporting many languages.
- Machine language: Binary instructions directly understood by the CPU.
- Fetch-decode-execute: The three stages of CPU instruction processing.
- Assembly language: A low-level language using mnemonics.
- High-level language: A programming language designed to be easier for humans to use.
- Syntax: Rules governing the structure of programs.
- Compiler: Translates a high-level program into a separate machine language program.
- Interpreter: Translates and executes instructions individually.
- IDE: Combines programming, translation, and testing tools.
- System software: Controls and manages computer operations.
- Application software: Supports everyday user tasks.

---

## Original Textbook Checkpoints

### Section 1.2 – Hardware

- **1.1** What is a program?
- **1.2** What is hardware?
- **1.3** List the five major components of a computer system.
- **1.4** What part of the computer actually runs programs?
- **1.5** What part of the computer serves as a work area to store a program and its data while the program is running?
- **1.6** What part of the computer holds data for long periods of time, even when there is no power to the computer?
- **1.7** What part of the computer collects data from people and from other devices?
- **1.8** What part of the computer formats and presents data for people or other devices?

### Section 1.3 – How Computers Store Data

- **1.9** What amount of memory is enough to store a letter of the alphabet or a small number?
- **1.10** What do you call a tiny “switch” that can be set to either on or off?
- **1.11** In what numbering system are all numeric values written as sequences of 0s and 1s?
- **1.12** What is the purpose of ASCII?
- **1.13** What encoding scheme is extensive to represent all the characters of all the languages in the world?
- **1.14** What do the terms “digital data” and “digital device” mean?

### Section 1.4 – How a Program Works

- **1.15** A CPU understands instructions that are written only in what language?
- **1.16** A program has to be copied into what type of memory each time the CPU executes it?
- **1.17** When a CPU executes the instructions in a program, it is engaged in what process?
- **1.18** What is assembly language?
- **1.19** What type of programming language allows you to create powerful and complex programs without knowing how the CPU works?
- **1.20** Each language has a set of rules that must be strictly followed when writing a program. What is this set of rules called?
- **1.21** What do you call a program that translates a high-level language program into a separate machine language program?
- **1.22** What do you call a program that both translates and executes the instructions in a high-level language program?
- **1.23** What type of mistake is usually caused by a misspelled key word, a missing punctuation character, or the incorrect use of an operator?

### Section 1.5 – Types of Software

- **1.24** What fundamental set of programs controls the internal operations of the computer’s hardware?
- **1.25** What do you call a program that performs a specialized task, such as a virus scanner, a file compression program, or a data backup program?
- **1.26** Word processing programs, spreadsheet programs, email programs, Web browsers, and game programs belong to what category of software?

---

## Mini Project
Title: Understanding a Computer System

Objective: Identify the major components of a computer, understand their functions, and classify different types of software.

Instructions:
1. Create a document titled Computer System Overview.
2. List the five major hardware components.
3. Write one function for each component.
4. Create a comparison table explaining RAM, ROM, and secondary storage.
5. List five examples of application software.
6. Classify the following software into system software or application software:
   - Windows
   - Microsoft Word
   - Virus scanner
   - Web browser
   - Compiler
7. Write a short explanation of how a program moves from secondary storage into RAM before the CPU executes it.
Expected Outcome:

A well-organized document demonstrating an understanding of computer hardware, memory, program execution, and software classifications.

Concepts Practiced:
- Computer hardware.
- Five major computer components.
- RAM, ROM, and secondary storage.
- Input and output devices.
- Program execution.
- System software and application software.