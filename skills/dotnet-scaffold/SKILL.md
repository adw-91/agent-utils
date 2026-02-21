---
name: dotnet-scaffold
description: Scaffold a new .NET solution with project structure, references, packages, git setup, and conventional commits. Use when starting a new C# project.
---

# .NET Solution Scaffolding

Interactive skill for creating a complete .NET solution from scratch with proper project structure, references, NuGet packages, and git history.

## When to Use

- Starting a new .NET project from scratch
- User says "create a new C# project", "scaffold a .NET solution", "set up a new API project"

## Workflow

### Phase 1: Gather Requirements

Ask the user (use AskUserQuestion):

1. **Solution name** — What should the solution be called? (e.g., `MyApp`)
2. **Project types needed** — Which projects? Options:
   - `webapi` — ASP.NET Core Web API
   - `blazorwasm` — Blazor WebAssembly
   - `blazorserver` — Blazor Server
   - `classlib` — Class library (for Core/domain, Services/business logic)
   - `xunit` / `nunit` / `mstest` — Test project
   - `worker` — Background service
   - `console` — Console application
3. **Architecture pattern** — Common structures:
   - **API + Core + Services + Tests** (standard layered)
   - **API + Web + Core + Services + Tests** (with UI)
   - **Custom** — let user specify
4. **Key NuGet packages** — Common stacks:
   - EF Core + SQLite/PostgreSQL/SQL Server
   - Serilog logging
   - Microsoft.Graph
   - Hangfire scheduling
   - FluentValidation
   - AutoMapper
   - Or custom list

### Phase 2: Create Solution Structure

Execute in order, committing after each logical step:

#### Step 1: Git Setup (if not already a repo)

```bash
git init
```

Create `.gitignore` with standard .NET ignores:
- Build outputs (`bin/`, `obj/`, `Debug/`, `Release/`)
- IDE files (`.vs/`, `.vscode/`, `*.suo`, `*.user`)
- NuGet artifacts
- Database files (`*.db`, `*.db-shm`, `*.db-wal`)
- User secrets and keys
- Test results

Create `.gitattributes`:
```
* text=auto eol=lf
*.{cmd,[cC][mM][dD]} text eol=crlf
*.{bat,[bB][aA][tT]} text eol=crlf
```

Commit: `chore: initialize git with .gitignore and .gitattributes`

#### Step 2: Create Solution and Projects

```bash
dotnet new sln -n <SolutionName>

# Create each project
dotnet new <template> -n <SolutionName>.<ProjectName>

# Add all to solution
dotnet sln add <each .csproj>
```

Commit: `chore: create solution and project structure`

#### Step 3: Configure Project References

Set up references based on architecture:
- API → Core, Services
- Services → Core
- Web → Core (if Blazor)
- Tests → Core, Services

```bash
dotnet add <Project.csproj> reference <Dependency.csproj>
```

Commit: `chore: configure project references`

#### Step 4: Install NuGet Packages

Install packages per project based on user's choices. Group commits by project:

```bash
cd <ProjectName>
dotnet add package <PackageName>
```

Commit per project: `chore(<scope>): add <description> packages`

#### Step 5: Verify Build

```bash
dotnet build
dotnet test  # if test project exists
```

Commit (if any fixes needed): `fix: resolve build issues`

### Phase 3: Optional Extras

Ask the user if they want any of these:

1. **EF Core DbContext** — Create a basic DbContext in the Core/data project
2. **appsettings.json** — With connection strings, logging config
3. **Serilog configuration** — In Program.cs
4. **Swagger/OpenAPI** — Already included in webapi template, but can configure
5. **CLAUDE.md** — Generate project-specific instructions
6. **docs/ directory** — With PROJECT_OVERVIEW.md template

### Phase 4: Summary

After scaffolding, display:
- Solution structure tree
- Git log of commits made
- Build status
- Next steps (what to implement first)

## Conventions

- **Conventional commits** throughout: `feat:`, `chore:`, `fix:`, `test:`, `docs:`
- **Scoped commits** for per-project changes: `chore(api):`, `chore(core):`
- **One logical step per commit** — don't bundle unrelated changes
- **Feature branch** — create from `develop` or `main` as appropriate
- **Verify build** after package installation before moving on

## Example Session

```
User: Create a new .NET project for a task management API

Skill gathers:
  - Name: TaskManager
  - Projects: webapi, classlib (Core), classlib (Services), xunit (Tests)
  - Packages: EF Core + SQLite, Serilog, FluentValidation

Skill creates:
  TaskManager/
  ├── TaskManager.sln
  ├── TaskManager.Api/          (webapi)
  ├── TaskManager.Core/         (classlib - domain)
  ├── TaskManager.Services/     (classlib - business logic)
  └── TaskManager.Tests/        (xunit)

With 5 focused commits:
  1. chore: initialize git with .gitignore and .gitattributes
  2. chore: create solution and project structure
  3. chore: configure project references
  4. chore(core): add EF Core and SQLite packages
  5. chore(api): add Serilog and hosting packages
```
