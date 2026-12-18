# Git Branch Management Cheatsheet

A practical guide to creating independent branches, keeping branch
history, and deleting local or GitHub branches.

------------------------------------------------------------------------

## 1. Create an independent branch with only one folder

Use this when you want a branch to have its **own, separate commit
history** and contain only a specific folder.

### Commands

``` bash
# Create a new branch with no parent commit
git switch --orphan new-branch

# Add only the folder you want in this branch
git add Folder-C/

# Create the first commit
git commit -m "Initial commit for Folder-C"

# Push the branch to GitHub
git push -u origin new-branch
```

Replace `new-branch` and `Folder-C/` with your actual branch and folder
names.

### Important: What happens to the other files?

When you switch to an orphan branch, Git creates a branch with no
previous commit history and clears the index. Depending on your Git
state, files from the previous branch may still remain in your working
directory, but they are not automatically part of the new branch's
commit.

By running `git add Folder-C/`, you stage only that folder. The other
files will not be included in the commit unless you add them.

You can check what will be committed before committing:

``` bash
git status
git diff --cached --stat
```

If you want to remove unwanted leftover files from your local working
directory, delete only the specific folders or files you no longer need.
Be careful with cleanup commands such as `git clean`, because they can
permanently delete untracked files.

------------------------------------------------------------------------

## 2. Keep the existing history but remove other folders

Use this when the new branch should remain part of the same project
history, but its latest version should contain only `Folder-C`.

### Commands

``` bash
# Remove the folders you do not want in this branch
git rm -r Folder-A Folder-B

# Stage any other changes you want to include
git add .

# Commit the changes
git commit -m "Keep only Folder-C"

# Push the branch to GitHub
git push
```

Replace `Folder-A`, `Folder-B`, and `Folder-C` with your actual folder
names.

### Important

-   `git rm -r` removes the selected folders from both the working
    directory and Git tracking.
-   This creates a new commit recording the deletions.
-   Earlier commits still contain the old files. The files disappear
    from the branch's latest snapshot, not from its entire history.
-   Run `git status` before committing to review the changes.

------------------------------------------------------------------------

## 3. Delete a local branch

A local branch exists on your computer.

### Step 1: Switch to another branch

You cannot delete the branch you are currently using.

``` bash
git switch main
```

### Step 2: Delete the local branch

``` bash
git branch -d getAllEmployees
```

The `-d` option safely deletes the branch only if Git considers it
merged.

If Git refuses because the branch has unmerged work, and you are certain
you no longer need that branch or its commits, force-delete it:

``` bash
git branch -D getAllEmployees
```

### Step 3: Check local branches

``` bash
git branch
```

------------------------------------------------------------------------

## 4. Delete a remote GitHub branch

A remote branch is stored on GitHub. Deleting your local branch does not
delete the GitHub branch.

### Delete the remote branch

``` bash
git push origin --delete getAllEmployees
```

### Refresh your remote branch references

``` bash
git fetch --prune
```

`git fetch --prune` removes stale remote-tracking references for
branches that no longer exist on the remote. It does not delete local
branches.

------------------------------------------------------------------------

## 5. List and check branches

### Show local branches

``` bash
git branch
```

### Show remote-tracking branches

``` bash
git branch -r
```

### Show all local and remote-tracking branches

``` bash
git branch -a
```

------------------------------------------------------------------------

## 6. Quick reference

  Task                                 Command
  ------------------------------------ ----------------------------------------
  Create an orphan branch              `git switch --orphan new-branch`
  Stage one folder                     `git add Folder-C/`
  Commit changes                       `git commit -m "Your commit message"`
  Push a new branch                    `git push -u origin new-branch`
  Remove folders from current branch   `git rm -r Folder-A Folder-B`
  Switch to main                       `git switch main`
  Safely delete a local branch         `git branch -d branch-name`
  Force-delete a local branch          `git branch -D branch-name`
  Delete a GitHub branch               `git push origin --delete branch-name`
  Prune deleted remote references      `git fetch --prune`
  List local branches                  `git branch`
  List remote branches                 `git branch -r`
  List all branches                    `git branch -a`
  Check working-tree status            `git status`

------------------------------------------------------------------------

## 7. A few safety reminders

1.  Run `git status` before switching branches, deleting files, or
    committing.
2.  Commit or stash important uncommitted changes before switching
    branches.
3.  An orphan branch has independent history; it is not based on the
    branch you were previously using.
4.  Deleting a local branch and deleting a GitHub branch are two
    separate operations.
5.  Use `git branch -D` only when you are sure you do not need the
    unmerged work.
6.  Before pushing, review the staged changes with
    `git diff --cached --stat` and `git status`.

**Tip:** If your goal is to keep separate practice projects in separate
GitHub branches, an orphan branch can be useful. If the folders are
parts of one project that should share history, use ordinary branches
instead.
