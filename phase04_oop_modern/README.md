# Phase 4 — OOP and modern Python

**Weeks 17–22 · ~32 sessions**

This is the phase that makes agent-framework code readable. LangChain, LangGraph, the Anthropic and OpenAI SDKs, Pydantic and scikit-learn are built almost entirely from the ideas here: classes, dataclasses, type hints, generators, decorators and context managers.

| # | Lesson | Practice | Sessions |
|---|---|---|---|
| 4.01 | [Classes](4.01_classes/4.01_classes_lesson.ipynb) | [practice](4.01_classes/4.01_classes_practice.ipynb) | 4 |
| 4.02 | [Special methods and properties](4.02_special_methods/4.02_special_methods_lesson.ipynb) | [practice](4.02_special_methods/4.02_special_methods_practice.ipynb) | 2 |
| 4.03 | [Inheritance, composition and ABCs](4.03_inheritance_composition/4.03_inheritance_composition_lesson.ipynb) | [practice](4.03_inheritance_composition/4.03_inheritance_composition_practice.ipynb) | 3 |
| 4.04 | [Dataclasses and type hints](4.04_dataclasses_type_hints/4.04_dataclasses_type_hints_lesson.ipynb) | [practice](4.04_dataclasses_type_hints/4.04_dataclasses_type_hints_practice.ipynb) | 4 |
| 4.05 | [Pydantic](4.05_pydantic/4.05_pydantic_lesson.ipynb) | [practice](4.05_pydantic/4.05_pydantic_practice.ipynb) | 3 |
| 4.06 | [Iterators and generators](4.06_iterators_generators/4.06_iterators_generators_lesson.ipynb) | [practice](4.06_iterators_generators/4.06_iterators_generators_practice.ipynb) | 3 |
| 4.07 | [Closures and decorators](4.07_closures_decorators/4.07_closures_decorators_lesson.ipynb) | [practice](4.07_closures_decorators/4.07_closures_decorators_practice.ipynb) | 4 |
| 4.08 | [Context managers](4.08_context_managers/4.08_context_managers_lesson.ipynb) | [practice](4.08_context_managers/4.08_context_managers_practice.ipynb) | 2 |
| 4.09 | [Modern Python: pattern matching, enums, protocols, generics](4.09_modern_python/4.09_modern_python_lesson.ipynb) | [practice](4.09_modern_python/4.09_modern_python_practice.ipynb) | 3 |
| ✔ | Checkpoint 4 — a mini tool framework | [checkpoint/checkpoint4_tool_framework.ipynb](checkpoint/checkpoint4_tool_framework.ipynb) | 4 |

**Tip:** turn on basic type checking now. In VS Code settings, search *Python › Analysis: Type Checking Mode* and set it to `basic`. Red squiggles will start catching mistakes before you run anything.

## Done when

You build Checkpoint 4 — a `@tool` decorator that turns ordinary Python functions into LLM-ready tool definitions with validated arguments — without looking anything up. At that point you understand what agent frameworks are doing under the hood.
