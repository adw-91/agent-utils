---
name: port-to
description: Port code from any language to any target language with feature parity. Dispatches analysis and research subagents. Usage: /port-to <target-language>
---

# Port To

Structured workflow for porting code between any languages with verified feature parity. Coordinates source analysis, target research, design mapping, implementation, and verification.

## When to Use

- User says "port X to Y", "rewrite this in Z", "convert to Node.js", "port-to rust"
- Porting a POC/prototype to a production language
- Migrating between frameworks (e.g., Flask → Express, Qt → egui)

## Invocation

```
/port-to <target-language>
```

Examples: `/port-to rust`, `/port-to node.js`, `/port-to go`, `/port-to csharp`

## Prerequisites

Before starting, confirm with the user (use AskUserQuestion):

1. **Source files** — What files/modules are being ported? Where are they?
2. **Target language/framework** — What are we porting to? (from the argument)
3. **Target location** — Where should the new code go?
4. **Target project guidelines** — Does the target project have coding standards? (e.g., `CLAUDE.md`, `RUST_GUIDELINES.md`, `.eslintrc`)
5. **Module mapping** — Does the project have an existing mapping table? If not, we'll create one.

## Workflow

### Step 1: Analyze Source Code (Dispatch Subagent)

Dispatch a **haiku** subagent via the Task tool to analyze the source:

**Subagent prompt template:**
```
You analyze <SOURCE_LANGUAGE> source code to guide a port to <TARGET_LANGUAGE>.

Read these files:
- <file_list>

Document the following in structured format:

### Data Structures
For each class/struct/type/interface/record:
- Name, fields, and types
- Relationships (inheritance, composition, references)
- Mutability patterns

### External Dependencies
For each library/API/system call:
- What function/method is used
- What it does (behavior, not implementation)
- Input/output types

### Concurrency Model
- What runs concurrently? (threads, async, workers, goroutines)
- Synchronization patterns (locks, channels, signals, callbacks)
- Shared state and how it's protected

### Error Handling
- What errors/exceptions exist?
- Recovery strategies (retry, fallback, propagate, log-and-continue)
- User-facing vs internal errors

### State Management
- What state is held in memory?
- Caching strategies (TTL, LRU, event-based invalidation)
- Persistence patterns (DB, file, config)

### Feature Checklist
List every observable feature/behavior as a checkbox:
- [ ] Feature 1
- [ ] Feature 2
- [ ] ...
```

### Step 2: Research Target Equivalents (Dispatch Subagent)

Dispatch a **haiku** subagent to research idiomatic equivalents in the target language:

**Subagent prompt template:**
```
You are a research agent for <TARGET_LANGUAGE> development.

Based on this source analysis:
<paste Step 1 output>

For each external dependency and pattern identified:

1. Find the idiomatic <TARGET_LANGUAGE> equivalent
   - Use Context7 MCP for library/framework documentation
   - Use Microsoft Learn MCP for Microsoft/Azure/.NET APIs
   - Use web search as fallback for niche libraries
2. Identify required dependencies (packages, crates, modules)
3. Note any behavioral differences between source and target equivalents

Provide structured output:

### Dependencies
List all required packages/dependencies for the target project.

### Pattern Mappings
For each source pattern, provide:
- Idiomatic target equivalent
- Key differences in behavior or API
- Error handling approach in target language
- Any gotchas or breaking differences
```

### Step 3: Design Target Architecture

Map source patterns to idiomatic target patterns. Use this process:

1. **Don't transliterate — translate.** Port the *behavior*, not the syntax. A Python dict-of-lists doesn't need to become a `HashMap<Vec<>>` if a typed struct is clearer.

2. **Respect target idioms.** Every language has conventions:

   | Concern | Python | Rust | Node.js/TS | Go | C# |
   |---------|--------|------|------------|----|----|
   | Error handling | try/except | Result<T,E> + ? | try/catch or Result | error returns | try/catch or Result |
   | Null/absence | None | Option<T> | null/undefined | nil + ok pattern | null or Nullable<T> |
   | Collections | list, dict | Vec, HashMap | Array, Map/Object | slice, map | List, Dictionary |
   | Concurrency | threading/asyncio | tokio/threads+channels | async/await + event loop | goroutines+channels | async/await + Task |
   | Types | duck typing | strict static | TS strict / JS dynamic | strict static | strict static |
   | Logging | logging | tracing/log | winston/pino/console | log/slog | Serilog/ILogger |
   | Config | dict/env | config crate / env | dotenv / config | env / viper | appsettings / env |

3. **Design decisions to document:**
   - Error strategy for target language
   - Async vs sync (match target project's existing patterns)
   - Public API surface
   - Test framework choice

### Step 4: Implement

Follow the target project's guidelines (CLAUDE.md, linting rules, etc.).

**General implementation order:**
1. **Types/models** — data structures first
2. **Error types** — domain errors in target idiom
3. **Core logic** — business logic, data processing
4. **Integration** — API calls, I/O, external services
5. **Tests** — at minimum one test per public function/method
6. **UI** (if applicable)

**Quality gates** — run whatever the target project uses:
- **Rust:** `cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test`
- **Node.js/TS:** `npm run lint && npm test` (or equivalent)
- **Go:** `go vet ./... && golangci-lint run && go test ./...`
- **C#:** `dotnet build && dotnet test`
- **Python:** `ruff check && ruff format --check && pytest`

### Step 5: Verify Feature Parity

Use the checklist from Step 1. For each feature:
- [ ] Behavior matches source implementation
- [ ] Output/results are equivalent
- [ ] Error states handled appropriately for target language
- [ ] Edge cases covered
- [ ] Performance is acceptable

If possible, create a comparison test: run both source and target against the same inputs and diff the outputs.

## Common Cross-Language Pitfalls

| Pitfall | Solution |
|---------|----------|
| Transliterating syntax instead of porting behavior | Think about *what* the code does, not *how* it's written |
| Ignoring target language idioms | Read existing code in the target project for patterns |
| 1:1 file mapping | Target may need different module boundaries — fewer or more files |
| Dynamic → static type mismatch | Some Python dicts should become typed structs, not `Map<string, any>` |
| Exception swallowing → silent failures | Map each catch/except to explicit handling in target |
| Implicit global state | Make dependencies explicit (DI, parameters, context objects) |
| Test port neglect | Port tests too — they document expected behavior |

## Deliverables

For each module port:
1. Source files in target language, placed in correct project location
2. Error handling integrated with target project's patterns
3. Tests (ported from source or new)
4. UI integration (if applicable)
5. Updated module mapping table (if project maintains one)
6. Notes on any intentional behavioral differences from source
