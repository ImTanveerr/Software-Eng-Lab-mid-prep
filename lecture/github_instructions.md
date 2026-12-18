
# ==========================================
# 1. GO TO YOUR PROJECT DIRECTORY
# ==========================================

cd "/d/UIU _ Academic/SE lab"


# ==========================================
# 2. INITIALIZE GIT
# ==========================================

git init -b main

# If Git reports "dubious ownership", run:
# git config --global --add safe.directory "D:/UIU _ Academic/SE lab"


# ==========================================
# 3. CREATE .GITIGNORE
# ==========================================

touch .gitignore
echo ".vscode/" >> .gitignore


# ==========================================
# 4. CREATE AN EMPTY INITIAL COMMIT ON MAIN
# ==========================================

# This creates a common starting point for all branches.
# No project files are added to main at this stage.

git commit --allow-empty -m "Initialize repository"


# ==========================================
# 5. CREATE LECTURE BRANCH
# ==========================================

git switch -c lecture

git add lecture/
git commit -m "Add class lecture materials"


# ==========================================
# 6. CREATE PRACTISE BRANCH
# ==========================================

git switch main
git switch -c practise

git add practise/
git commit -m "Add Python practice codes"


# ==========================================
# 7. CREATE PROJECT BRANCH
# ==========================================

git switch main
git switch -c project

git add project/

# If database.json is located in the root directory:
if [ -f database.json ]; then
    git add database.json
fi

git commit -m "Add student API project and database"


# ==========================================
# 8. MERGE ALL BRANCHES INTO MAIN
# ==========================================

git switch main

git merge lecture
git merge practise
git merge project


# ==========================================
# 9. CHECK YOUR BRANCHES AND MERGE HISTORY
# ==========================================

git branch -a
git status
git log --oneline --graph --all


# ==========================================
# 10. CONNECT YOUR GITHUB REPOSITORY
# ==========================================

if git remote get-url origin >/dev/null 2>&1; then
    git remote set-url origin https://github.com/ImTanveerr/Software-Eng-Lab-mid-prep.git
else
    git remote add origin https://github.com/ImTanveerr/Software-Eng-Lab-mid-prep.git
fi

git remote -v


# ==========================================
# 11. PUSH ALL BRANCHES TO GITHUB
# ==========================================

git push -u origin main
git push -u origin lecture
git push -u origin practise
git push -u origin project


# ==========================================
# DONE!
# ==========================================

echo "All branches have been pushed to GitHub!"
