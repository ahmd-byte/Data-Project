# Git Flow Automation Script (PowerShell)

function Start-Feature {
    param (
        [Parameter(Mandatory=$true)]
        [string]$Name
    )
    
    Write-Host "Starting feature: $Name" -ForegroundColor Green
    
    # 1. Checkout main and pull latest
    git checkout main
    git pull origin main
    
    # 2. Create new branch
    $branchName = "feature/$Name"
    git checkout -b $branchName
    
    Write-Host "Switched to branch: $branchName" -ForegroundColor Cyan
}

function Finish-Feature {
    param (
        [Parameter(Mandatory=$true)]
        [string]$Message
    )
    
    # 1. Add all changes
    git add .
    
    # 2. Commit
    git commit -m "$Message"
    
    # 3. Push
    $currentBranch = git branch --show-current
    git push -u origin $currentBranch
    
    # 4. Open PR (requires GitHub CLI)
    if (Get-Command gh -ErrorAction SilentlyContinue) {
        Write-Host "Creating Pull Request..." -ForegroundColor Green
        gh pr create --title "$Message" --body "Automated PR for feature." --web
    } else {
        Write-Host "GitHub CLI (gh) not found. Please install it to automate PRs." -ForegroundColor Yellow
    }
}

# Usage:
# . .\git_flow.ps1
# Start-Feature "new-login-page"
# ... do work ...
# Finish-Feature "Implement new login page design"
