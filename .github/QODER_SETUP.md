# 🤖 Qoder Automated Review Setup

## Overview
This repository is configured with **Qoder automated code reviews** for the demo-code-review project.

## Workflows

### 1. Qoder Security Review (`qoder-review.yml`)
**Triggers:** PR opened, updated, or reopened

**Checks:**
- 🔒 Security vulnerabilities (Bandit)
- 📦 Dependency vulnerabilities (Safety)
- ✅ Code quality (Pylint)
- 📊 Style compliance (Flake8)

### 2. On-Demand Review (`qoder-on-comment.yml`)
**Triggers:** Comment containing `@qoder` or `/qoder`

**Commands:**
```
@qoder review                    # Full review
@qoder review security          # Security-only
@qoder review accessibility     # Accessibility check
@qoder review performance       # Performance analysis
```

## Usage

### Automatic Reviews
1. Create a pull request
2. Qoder automatically analyzes code
3. Results posted as PR comments

### Manual Trigger
Comment on any PR:
```
@qoder review this PR for security flaws
```

## Review Results

Reviews are posted as PR comments with:
- 📊 Summary of findings
- 🔴 Critical issues
- ⚠️ Warnings  
- 💡 Suggestions
- ✅ Passed checks

## Example Review Comment

```markdown
# 🤖 Qoder Automated Code Review

## 📊 Review Summary
PR: #123
Branch: feature/badminton-booking → main

## 🔒 Security Scan Results
✅ No critical vulnerabilities found

## ✅ Code Quality Analysis
Score: 8.5/10
```

## Configuration

Edit `.qoder/config.yml` to customize:
- Review triggers
- Security checks
- Code quality thresholds
- Comment style

## Artifacts

Security reports saved for 30 days:
- `bandit-report.json` - Security scan
- `safety-report.json` - Dependencies
- `security-report.md` - Full report

## Support

For issues:
1. Check workflow logs in Actions tab
2. Review `.qoder/config.yml`
3. Create issue with `qoder` label
