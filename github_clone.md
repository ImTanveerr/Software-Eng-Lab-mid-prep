# How to Clone a GitHub Repository Locally

This guide explains how to download an existing GitHub repository to your local computer, install its dependencies, and start working with it.

## 1. Prerequisites

Before cloning, make sure you have installed:

- [Git](https://git-scm.com/downloads)
- [Visual Studio Code](https://code.visualstudio.com/) (recommended)

Check whether Git is installed:

```bash
git --version
```

## 2. Copy the GitHub Repository URL

1. Open the GitHub repository.
2. Click the green **Code** button.
3. Select **HTTPS**.
4. Copy the repository URL.

Example:

```text
https://github.com/username/repository-name.git
```

## 3. Open Your Terminal

Open PowerShell, Command Prompt, or Git Bash.

Navigate to the directory where you want to store the repository.

Example:

```bash
cd "D:/UIU _ Academic/SE lab"
```

## 4. Clone the Repository

Run:

```bash
git clone https://github.com/username/repository-name.git
```

Replace the URL with your actual repository URL.

Git will download the repository, including its files and commit history.

## 5. Enter the Repository Folder

```bash
cd repository-name
```

For example:

```bash
cd Software-Eng-Lab-mid-prep
```

## 6. Open the Project in VS Code

```bash
code .
```

Alternatively, open VS Code manually and select **File → Open Folder**.

## 7. Check the Repository

Check the current branch:

```bash
git branch
```

Check the repository status:

```bash
git status
```

Check all available branches:

```bash
git branch -a
```

If you want to switch to another branch:

```bash
git switch lecture
```

Replace `lecture` with the branch you want.

If the branch exists only on GitHub, fetch it first:

```bash
git fetch origin
git switch --track origin/lecture
```

## 8. Install Project Dependencies

The commands depend on the project technology.

### Python project

```bash
# Create virtual environment
python -m venv venv

# Activate on Windows PowerShell
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### Node.js / Next.js project

```bash
# Install dependencies
pnpm install
```

If the project uses npm instead:

```bash
npm install
```

**Note:** Follow the README.md instructions because each project may have different setup requirements.

## 9. Get the Latest Changes from GitHub

If your teammates push new changes, update your local repository:

```bash
git pull origin main
```

If you are working on another branch:

```bash
git pull origin lecture
```

Replace the branch name accordingly.

## 10. Make Changes and Push Your Work

After making changes:

```bash
# Check modified files
git status

# Add changes
git add .

# Commit changes
git commit -m "Describe your changes"

# Push to GitHub
git push origin main
```

If working on another branch, replace `main` with your branch name.

---

## Complete Quick-Start Commands

For a quick clone and setup:

```bash
# 1. Navigate to your workspace
cd "D:/UIU _ Academic/SE lab"

# 2. Clone repository
git clone https://github.com/username/repository-name.git

# 3. Enter repository
cd repository-name

# 4. Check branches
git branch -a

# 5. Open in VS Code
code .

# 6. Install dependencies (Node.js example)
pnpm install

# 7. Check Git status
git status
```

## Important Git Commands for Team Collaboration

| Command | Purpose |
|---|---|
| `git clone URL` | Download a repository |
| `git status` | Check local changes |
| `git branch -a` | List all branches |
| `git switch branch-name` | Switch branches |
| `git fetch origin` | Download remote branch information |
| `git pull origin main` | Get latest changes |
| `git add .` | Stage all changes |
| `git commit -m "message"` | Save changes locally |
| `git push origin main` | Upload changes to GitHub |

## Important Notes

1. Clone a repository only once on a computer. For subsequent updates, use `git pull`.
2. Always check your current branch before making changes.
3. Pull the latest changes before starting work with your teammates.
4. Never share `.env` files or API keys.
5. Read the repository's `README.md` before installing or running the project.

**Remember:**

- `git clone` = Download the repository for the first time.
- `git pull` = Update an existing local repository.
- `git push` = Upload your local commits to GitHub.