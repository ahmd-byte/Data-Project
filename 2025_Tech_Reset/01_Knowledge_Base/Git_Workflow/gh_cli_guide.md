# Flawless Git & GitHub: CLI Mastery

## Why use the CLI?
Stop clicking around the website. Do everything from the terminal.

## 1. Setup
```bash
gh auth login
```

## 2. Pull Requests
- **Create**: `gh pr create` (Interactive) or `gh pr create --title "Fix bug" --body "Details..."`
- **List**: `gh pr list`
- **Checkout**: `gh pr checkout 123` (Switches to the branch for PR #123)
- **Merge**: `gh pr merge 123 --squash --delete-branch` (The "Flawless" merge)

## 3. Issues
- **Create**: `gh issue create --title "Bug in login" --body "Steps to reproduce..."`
- **View**: `gh issue view 123`

## 4. Repo Management
- **Clone**: `gh repo clone owner/repo`
- **View**: `gh repo view --web` (Opens in browser)

## 5. Aliases (The Secret Weapon)
Add these to your config (`gh alias set ...`) for speed:
- `gh alias set co 'pr checkout'` -> `gh co 123`
- `gh alias set pv 'pr view --web'` -> `gh pv 123`
