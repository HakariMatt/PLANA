# PLANA

![Plana](Plana.gif)

Fun side project that i started when i got bored at work.

**PLANA** (Postfix Language with Amalgamated Notation Approach) is a dynamically typed, interpreted postfix language. 
It is similar in principle to how Forth works, but with significant differences.
- It is not purely concatenative. It combines concatenative style with C-like syntax and control flow structures (hence "amalgamated" in the name).
- It is lexed by tokens instead of whitespace-separated words.
- It has proper AST representation that is compiled into bytecode and executed by a VM.

## Quick Start

`examples` folder has couple of examples that you can run:

```sh
$ ./plana examples/hello.plana
$ ./plana examples/FizzBuzz.plana
```
---

# Changelog

Format: [SemVer](https://semver.org/lang/en/) – `MAJOR.MINOR.PATCH`<br>
Date: ISO 8601 – YYYY-MM-DD

---
## 0.1.0 – 2026-07-18Z

### First working prototype
- All basic stack operations
- Control flow (`while`, `if`)
- Bytecode generation
- Minimal VM
---
