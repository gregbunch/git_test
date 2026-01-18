# CLAUDE.md - AI Assistant Guide

This document provides comprehensive guidance for AI assistants working with this repository.

## Repository Overview

**Repository**: git_test
**Purpose**: Learning and practicing Git and GitHub workflows
**Owner**: gregbunch
**Type**: Educational/Test Repository

This is a simple test repository created for learning Git version control and GitHub collaboration workflows. It serves as a sandbox environment for practicing various Git operations.

## Codebase Structure

```
git_test/
├── README.md           # Project overview and purpose
├── hello_world.txt     # Sample text file for Git practice
└── CLAUDE.md          # This file - AI assistant guidelines
```

### File Descriptions

- **README.md**: Contains the project description and learning objectives for Git/GitHub
- **hello_world.txt**: A simple text file used for practicing Git operations like editing, committing, and tracking changes
- **CLAUDE.md**: Documentation for AI assistants to understand the repository structure and conventions

## Development Workflow

### Branch Naming Conventions

This repository uses the following branch naming pattern for AI-assisted development:

```
claude/<description>-<session-id>
```

**Examples**:
- `claude/add-claude-documentation-Uv5Hn`
- `claude/update-readme-Xyz12`

**Important Rules**:
- All AI assistant branches MUST start with `claude/`
- Branch names should include a descriptive slug
- Session IDs should be appended at the end
- Branch names use kebab-case for readability

### Git Commit Conventions

Based on the commit history, this repository follows simple, descriptive commit messages:

**Pattern**: `<Action> <target file(s)>`

**Examples**:
- ✅ "Edit README.md and hello_world.txt"
- ✅ "Create README.md"
- ✅ "Add hello_world.text"

**Guidelines**:
- Use present tense verbs (Edit, Create, Add, Update, Remove)
- Specify the files or features affected
- Keep messages concise and clear
- For multiple files, list them separated by "and"

### Git Push Requirements

**Critical**: When pushing to remote, always use:
```bash
git push -u origin <branch-name>
```

**Retry Logic**:
- If push fails due to network errors, retry up to 4 times
- Use exponential backoff: 2s, 4s, 8s, 16s
- Only retry on network errors, not permission errors

**Branch Validation**:
- Branch MUST start with `claude/`
- Branch MUST end with matching session ID
- Otherwise, push will fail with 403 HTTP code

## AI Assistant Guidelines

### When Working on This Repository

1. **Understand the Learning Context**
   - This is a test repository for learning Git
   - Changes should be simple and educational
   - Avoid over-engineering or complex solutions

2. **File Operations**
   - Always read files before modifying them
   - Keep changes simple and clear
   - Document what you're doing in commit messages

3. **Git Operations**
   - Always work on the designated `claude/*` branch
   - Never push to main/master without explicit permission
   - Use clear, descriptive commit messages following the patterns above
   - Always push with `-u origin <branch-name>`

4. **Commit Workflow**
   ```bash
   # 1. Check status
   git status

   # 2. Stage changes
   git add <files>

   # 3. Commit with descriptive message
   git commit -m "Action target-files"

   # 4. Push to remote
   git push -u origin claude/<branch-name>
   ```

5. **Pull Request Creation**
   - Analyze ALL commits in the branch (not just the latest)
   - Use git log and git diff to understand full changes
   - Create clear PR descriptions with:
     - Summary of changes (bullet points)
     - Test plan or verification steps
   - Include the PR URL when complete

### Code Quality Standards

Since this is a test/learning repository:

- **Simplicity**: Keep changes minimal and focused
- **Clarity**: Make it easy to understand what changed and why
- **Educational Value**: Changes should help demonstrate Git concepts
- **No Over-Engineering**: Don't add unnecessary complexity

### Common Tasks

#### Adding a New File
```bash
# Create the file
echo "content" > newfile.txt

# Stage and commit
git add newfile.txt
git commit -m "Add newfile.txt"
git push -u origin claude/<branch-name>
```

#### Editing an Existing File
```bash
# Make your changes, then:
git add <modified-file>
git commit -m "Edit <modified-file>"
git push -u origin claude/<branch-name>
```

#### Checking Repository Status
```bash
# See what's changed
git status

# See recent commits
git log --oneline -10

# See differences
git diff
```

## Repository History

The repository has the following commit history (as of last analysis):

1. `c9278ef` - Edit README.md and hello_world.txt
2. `5dac3a4` - Create README.md
3. `2594039` - Edit hello_world.txt
4. `d2e19d0` - Add hello_world.text

This shows a pattern of incremental learning and practicing basic Git operations.

## Best Practices for AI Assistants

### DO:
- ✅ Read files before editing them
- ✅ Use simple, clear commit messages
- ✅ Follow the existing patterns in the repository
- ✅ Work on designated `claude/*` branches
- ✅ Push changes when tasks are complete
- ✅ Keep changes focused and minimal

### DON'T:
- ❌ Push to main/master without permission
- ❌ Over-engineer simple solutions
- ❌ Add unnecessary files or complexity
- ❌ Skip reading files before editing
- ❌ Use vague commit messages
- ❌ Force push to main/master branches

## Questions to Ask

Before making changes, consider asking the user:

1. **Scope**: "What specific changes would you like me to make?"
2. **Files**: "Which files should I modify?"
3. **Testing**: "How would you like me to verify the changes?"
4. **Commit Strategy**: "Should I make one commit or multiple commits?"

## Emergency Procedures

### If You Make a Mistake

1. **Check status**: `git status`
2. **See recent commits**: `git log --oneline -5`
3. **If not pushed yet**: `git reset HEAD~1` (soft reset)
4. **If already pushed**: Create a new commit to fix the issue
5. **Never force push** to main/master

### If Push Fails

1. Check that branch name starts with `claude/`
2. Check that branch name ends with correct session ID
3. Verify network connectivity
4. Retry with exponential backoff (up to 4 times)
5. If still failing, report the error to the user

## Summary

This repository is a simple Git learning environment. Keep changes minimal, clear, and educational. Follow the established patterns for branch naming and commit messages. Always work on `claude/*` branches and push changes when complete.

---

**Last Updated**: 2026-01-18
**Repository Owner**: gregbunch
**AI Assistant**: Claude (Anthropic)
