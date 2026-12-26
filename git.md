> - Title: Git Comprehensive Guide
> - Scope: Git (local), GitHub/GitLab (remote concepts)
> - Target OS: Linux (Linux Mint XFCE compatible)
> - Skill Level: Beginner → Advanced

> [!IMPORTANT]
> This document focuses on **Git itself**, not a specific hosting provider.
> GitHub, GitLab, and Bitbucket are **services** built on top of Git.
> Understanding Git fundamentals first is critical.

# WARNING
> [!WARNING]
> Git is a powerful tool. Misusing commands like `reset`, `rebase`, or `clean`
> can permanently destroy work if you do not understand their effects.
> Always commit early and often.

# Table of Contents
- [What Is Git](#what-is-git)
- [Why Git Exists](#why-git-exists)
- [Core Concepts](#core-concepts)
- [Repository Structure](#repository-structure)
- [The Git Workflow](#the-git-workflow)
- [Installing Git](#installing-git)
- [Initial Configuration](#initial-configuration)
- [Basic Commands](#basic-commands)
- [The Staging Area Explained](#the-staging-area-explained)
- [Commits and History](#commits-and-history)
- [Branching](#branching)
- [Merging vs Rebasing](#merging-vs-rebasing)
- [Remote Repositories](#remote-repositories)
- [Undoing Mistakes](#undoing-mistakes)
- [Tags and Releases](#tags-and-releases)
- [Git Ignore](#git-ignore)
- [Visual Mental Models](#visual-mental-models)
- [Best Practices](#best-practices)
- [Common Mistakes](#common-mistakes)
- [Advanced Concepts](#advanced-concepts)
- [Troubleshooting](#troubleshooting)

# What Is Git
Git is a **distributed version control system** that tracks changes to files over time.

Key properties:
- Distributed (every clone is a full repository)
- Fast
- Content-addressed (SHA-1 / SHA-256 hashes)
- Designed for non-linear development

Git tracks **snapshots**, not differences.

# Why Git Exists

Before Git:
- Centralized systems (SVN, CVS)
- Single point of failure
- Poor branching support

Git solves:
- Collaboration conflicts
- History tracking
- Safe experimentation
- Offline work

# Core Concepts

| Concept | Meaning |
|------|--------|
| Repository | A Git-tracked project |
| Commit | A snapshot of changes |
| Branch | A movable pointer to commits |
| HEAD | Current position in history |
| Remote | Another copy of the repository |
| Clone | Copying a repository |
| Fork | Server-side copy (hosting concept) |

# Repository Structure

A Git repository consists of:
```
project/
├── .git/
│   ├── objects/
│   ├── refs/
│   ├── HEAD
│   └── config
└── files...
```

⚠️ Deleting `.git/` destroys version history.

# The Git Workflow

```
Working Directory → Staging Area → Repository
```

Visual flow:
```
edit → git add → git commit → git push
```

# Installing Git

On Linux Mint:
```bash
sudo apt update
sudo apt install git
```

Verify:
```bash
git --version
```

# Initial Configuration

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Optional quality-of-life:
```bash
git config --global init.defaultBranch main
git config --global core.editor nano
```

# Basic Commands

Initialize repository:
```bash
git init
```

Check status:
```bash
git status
```

Stage files:
```bash
git add file.py
git add .
```

Commit:
```bash
git commit -m "Meaningful message"
```

# The Staging Area Explained

The staging area allows **controlled commits**.

```
Untracked → Modified → Staged → Committed
```

Why it exists:
- Partial commits
- Clean history
- Logical grouping of changes

# Commits and History

View history:
```bash
git log
```

Compact view:
```bash
git log --oneline --graph --decorate
```

Each commit:
- Has a unique hash
- Points to a parent commit
- Represents a snapshot

# Branching

Branches are **lightweight pointers**.

Create branch:
```bash
git branch feature-x
```

Switch branch:
```bash
git switch feature-x
```

Create + switch:
```bash
git switch -c feature-x
```

# Merging vs Rebasing

## Merge
```bash
git merge feature-x
```
✔ Preserves history
❌ Can create merge commits

## Rebase
```bash
git rebase main
```
✔ Linear history
❌ Rewrites history

⚠️ Never rebase shared branches.

# Remote Repositories

Add remote:
```bash
git remote add origin https://example.com/repo.git
```

Push:
```bash
git push -u origin main
```

Pull:
```bash
git pull
```

Fetch (safe):
```bash
git fetch
```

# Undoing Mistakes

Undo unstaged changes:
```bash
git restore file.py
```

Unstage:
```bash
git restore --staged file.py
```

Undo last commit (keep changes):
```bash
git reset --soft HEAD~1
```

⚠️ `git reset --hard` deletes work.

# Tags and Releases

Create tag:
```bash
git tag v1.0.0
```

Push tags:
```bash
git push --tags
```

Tags mark **important points** in history.

# Git Ignore

`.gitignore` prevents tracking files:
```
venv/
__pycache__/
*.log
.env
```

Tracked files are not affected retroactively.

# Visual Mental Models

Commit graph:
```
A---B---C main
     \
      D---E feature
```

HEAD pointer:
```
HEAD → main → C
```

# Best Practices

- Commit small, logical changes
- Write meaningful messages
- Pull before pushing
- Use branches for features
- Protect main branch

# Common Mistakes

❌ One massive commit
❌ Committing generated files
❌ Working directly on main
❌ Force-pushing shared branches

# Advanced Concepts

- Reflog
- Cherry-pick
- Interactive rebase
- Submodules
- Hooks

Example:
```bash
git reflog
```

# Troubleshooting

## Merge conflicts
Git marks conflicts:
```
<<<<<<< HEAD
=======
>>>>>>> branch
```

Resolve manually → `git add` → `git commit`

## "Detached HEAD" state
You checked out a commit directly.

Fix:
```bash
git switch main
```

---

**Rule of thumb:**
> If you are unsure, do not rewrite history.

This guide can serve as a **reference, teaching document, or README**.

