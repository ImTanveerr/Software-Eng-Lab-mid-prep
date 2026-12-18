# Git & GitHub Workflow Guide

A step-by-step guide to managing a project with multiple Git branches and merging them into `main`.

## 1. Project Structure

Our repository is organized into three separate folders:

```text
SE lab/
│
├── lecture/
├── practise/
├── project/
│   └── database.json
│
├── .gitignore
└── .git/
```

We will maintain four branches:

| Branch | Purpose |
|---|---|
| `main` | Contains all merged work |
| `lecture` | Contains lecture materials |
| `practise` | Contains practice codes |
| `project` | Contains the main project |

## 2. Complete Setup: From Start to Finish

Follow these commands when setting up a new local repository.

### Step 1: Open the project directory

```bash
cd "/d/UIU _ Academic/SE lab"
```

### Step 2: Initialize Git

```bash
git init -b main
```

If Git reports a *dubious ownership* error, run:

```bash
git config --global --add safe.directory "D:/UIU _ Academic/SE lab"
```

### Step 3: Create a `.gitignore` file

We don't need to upload VS Code workspace settings.

```bash
touch .gitignore
echo ".vscode/" >> .gitignore
```

### Step 4: Create an empty initial commit on main

We create an empty commit so that all three branches share a common starting point.

```bash
git commit --allow-empty -m "Initialize repository"
```

No project files are added to `main` at this stage.

### Step 5: Create the lecture branch

```bash
git switch -c lecture

git add lecture/
git commit -m "Add class lecture materials"
```

### Step 6: Create the practise branch

```bash
git switch main
git switch -c practise

git add practise/
git commit -m "Add Python practice codes"
```

### Step 7: Create the project branch

```bash
git switch main
git switch -c project

git add project/

# If database.json is located in the root directory:
git add database.json

git commit -m "Add student API project and database"
```

**Note:** If `database.json` is already inside the `project/` folder, you don't need the separate `git add database.json` command.

### Step 8: Merge all branches into main

```bash
git switch main

git merge lecture
git merge practise
git merge project
```

Now `main` contains all three folders.

### Step 9: Verify branches and merge history

```bash
git branch -a
git status
git log --oneline --graph --all
```

### Step 10: Connect the GitHub repository

```bash
git remote add origin https://github.com/ImTanveerr/Software-Eng-Lab-mid-prep.git
```

If `origin` already exists, update its URL instead:

```bash
git remote set-url origin https://github.com/ImTanveerr/Software-Eng-Lab-mid-prep.git
```

Verify the remote:

```bash
git remote -v
```

### Step 11: Push all branches to GitHub

```bash
git push -u origin main
git push -u origin lecture
git push -u origin practise
git push -u origin project
```

**Setup complete!** All four branches are now available on GitHub.

---

## 3. Future Workflow: Updating Existing Branches

After the initial setup, you don't need to repeat all the previous steps.

### A. Update lecture branch

```bash
git switch lecture

# Make changes to lecture files...

git add lecture/
git commit -m "Update lecture materials"
git push origin lecture
```

### B. Update practise branch

```bash
git switch practise

# Make changes to practice files...

git add practise/
git commit -m "Update Python practice codes"
git push origin practise
```

### C. Update project branch

```bash
git switch project

# Make changes to project files...

git add project/
git commit -m "Update student API project"
git push origin project
```

---

## 4. Merge Updated Branches into main

Whenever you want to combine the latest work into `main`, run:

```bash
git switch main

git pull origin main

git merge lecture
git merge practise
git merge project

git push origin main
```

If a merge conflict occurs:

1. Open the conflicting files.
2. Resolve the conflicts manually.
3. Save the files.
4. Run:

```bash
git add .
git commit
git push origin main
```

---

## 5. Useful Git Commands

| Command | Purpose |
|---|---|
| `git status` | Check current changes |
| `git branch` | List local branches |
| `git branch -a` | List all branches |
| `git switch main` | Switch to main |
| `git switch project` | Switch to project |
| `git add .` | Stage all changes |
| `git add folder/` | Stage a specific folder |
| `git commit -m "message"` | Save changes |
| `git merge project` | Merge project into current branch |
| `git push origin main` | Push main to GitHub |
| `git pull origin main` | Pull latest main from GitHub |
| `git log --oneline --graph --all` | View commit history |

---

## 6. Important Rules

1. Always check your current branch using `git branch` or `git status`.
2. Make changes in the appropriate branch.
3. Commit your changes before switching branches.
4. Push your individual branch after updating it.
5. Merge branches into `main` when the work is ready.
6. Never run `git init` again in an already initialized repository.
7. Avoid committing unnecessary files such as `node_modules/`, `.env`, or local editor settings.

## Final Git Workflow

```text
                ┌──────────────┐
                │     main     │
                │ Empty initial│
                │    commit    │
                └──────┬───────┘
                       │
          ┌────────────┼────────────┐
          │            │            │
          ▼            ▼            ▼
     ┌─────────┐  ┌─────────┐  ┌─────────┐
     │ lecture │  │ practise│  │ project │
     └────┬────┘  └────┬────┘  └────┬────┘
          │            │            │
          └────────────┼────────────┘
                       │
                       ▼
                ┌──────────────┐
                │     main     │
                │  All merged  │
                │    folders   │
                └──────┬───────┘
                       │
                       ▼
                ┌──────────────┐
                │    GitHub    │
                │  Push all    │
                │   branches   │
                └──────────────┘
```

**Remember:** Work in individual branches, merge into `main`, and push your changes to GitHub.