# Getting started

## Before you copy

- Check that your employer allows you to bring in outside open source material, and who approves it.
- Decide who can read the private repository. Playbooks and detection rules tell an attacker what you can and cannot see, so default to the security team only.
- Never put company data in the public copy, even briefly. Git history keeps it, and other people may already have cloned it.

## Copy it into your private Git

This works on GitHub, GitLab, Bitbucket, Azure DevOps, or a self-hosted server. It starts a clean history, so nothing links your private repo to the public one.

1. Create an **empty private** repository in your company's Git. Do not add a README.
2. Run these commands:

   ```bash
   git clone --depth 1 <public-template-url> soc
   cd soc
   rm -rf .git
   git init -b main
   git add -A
   git commit -m "Start from SOC starter template"
   git remote add origin <company-private-url>
   git remote -v   # check that origin is the private URL
   git push -u origin main
   ```

On Windows, turn on Developer Mode and run `git config --global core.symlinks true` before you clone. The links in `.claude/skills/` need it.

On GitHub you can use **Use this template** instead, if your company account can see the public repo. Choose **Private** as the visibility.

## Make it yours

1. Install the tools: `python -m pip install -r requirements.txt`, then `pre-commit install`.
2. Copy `org-values.example.yaml` to `org-values.yaml` and fill in what you know. Git ignores that file.
3. Preview with `python scripts/placeholders.py fill`, then apply with `python scripts/placeholders.py fill --write`. Values that you leave blank stay as placeholders.
4. See what is left at any time with `python scripts/placeholders.py list`.
5. Run `python scripts/validate.py`.
6. Keep or remove the product setup in [stacks/](stacks/README.md).

## Lock the repository down

- [ ] Visibility is private, and access goes through groups rather than individuals.
- [ ] `main` is protected: a pull request, one approval, code owner review, and the `validate` check are required. Force pushes are off.
- [ ] Secret scanning and push protection are on, if your plan includes them.
- [ ] The teams in `.github/CODEOWNERS` exist.
- [ ] CI runners are allowed to download from PyPI and GitHub releases, or the workflow points to your internal mirror.
- [ ] Audit logs from the Git platform reach your SIEM. This repository is a target too.

If you are not on GitHub, port `.github/workflows/validate.yml` to your CI system. It only runs a few commands.

## Turn templates into real documents

Every document has a `status` in the block at the top:

| Status | Meaning |
| --- | --- |
| `template` | Starter text. Nobody has agreed to it. |
| `draft` | Someone is adapting it. |
| `approved` | In force. Needs a real owner, a review date, and no placeholders. The checks enforce this. |
| `retired` | Kept for history. |

Change the status in a pull request, so the approval is recorded. Start in the order that [program/roadmap.md](program/roadmap.md) gives, and delete what you will not use.

## Pull in later template updates

Your private repo has its own history, so take updates file by file:

```bash
git remote add template <public-template-url>
git remote set-url --push template DISABLED   # makes an accidental push fail
git fetch template
git diff HEAD template/main -- scripts schemas
git checkout template/main -- scripts/validate.py
```

Only ever pull from the template. If you improve something generic, write it again in the public repo by hand instead of pushing from the company clone.
