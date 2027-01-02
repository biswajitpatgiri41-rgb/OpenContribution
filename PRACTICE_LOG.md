# Git and GitHub Practice Log

A running set of short exercises for learning Git and GitHub. Each entry records one concept and a command or workflow to try locally.

## 01. Document the working tree

The working tree contains the files currently checked out. Use `git status` to see modified, staged, and untracked files.

## 02. Explain the staging area

The staging area is the proposed snapshot for the next commit. Use `git add <file>` to stage a selected file.

## 03. Practice a focused commit

A focused commit groups one related change. Keep the message short and describe the purpose of the change.

## 04. Inspect commit history

Use `git log --oneline --decorate` to review recent commits and their references.

## 05. Compare file changes

Use `git diff` for unstaged changes and `git diff --staged` for changes prepared for commit.

## 06. Create a feature branch

Use `git switch -c feature/example` to create and move to a new branch without changing the main branch.

## 07. Switch between branches

Use `git switch main` to return to the main branch after checking that local changes are safe.

## 08. Understand branch divergence

Branches can point to different commits. Compare them with `git log main..feature/example --oneline`.

## 09. Merge a completed branch

After reviewing a feature branch, merge it with `git merge feature/example` while on the target branch.

## 10. Recognize merge conflicts

A merge conflict occurs when Git cannot automatically combine competing edits. Resolve the marked sections, then stage the result.

## 11. Undo an unstaged edit

Use `git restore <file>` to discard unstaged edits to a tracked file. Check the diff before doing this.

## 12. Unstage a file safely

Use `git restore --staged <file>` to remove a file from the staging area while keeping its working-tree edits.

## 13. Rename a tracked file

Use `git mv old-name new-name` so the rename is recorded as a filesystem change for the next commit.

## 14. Ignore generated files

Add patterns such as `__pycache__/` and `.venv/` to `.gitignore` to keep generated files out of normal staging.

## 15. Review a single commit

Use `git show <commit>` to inspect the files and patch introduced by one commit.

## 16. Use remote tracking

Use `git remote -v` to inspect configured remotes and `git fetch origin` to retrieve remote references.

## 17. Synchronize with the remote

Use `git pull --ff-only` when a fast-forward update is possible and you want to avoid an accidental merge commit.

## 18. Publish local commits

Use `git push -u origin <branch>` to publish a branch and set its upstream tracking reference.

## 19. Open a pull request

A pull request proposes merging one branch into another and provides a place for review and discussion.

## 20. Keep commits understandable

Prefer small, reviewable commits with clear messages so future contributors can understand the project's history.


## 21. Use git stash

Use `git stash push -m "work in progress"` to temporarily save tracked working-tree changes before switching tasks.

## 22. Inspect stashed work

Run `git stash list` to see saved work and `git stash show -p stash@{0}` to inspect a stash before applying it.

## 23. Apply a stash safely

Use `git stash apply` to restore saved changes while keeping the stash available; use `git stash pop` only when ready to remove it.

## 24. Cherry-pick a commit

Use `git cherry-pick <commit>` to apply one existing commit onto the current branch after checking its context.

## 25. Revert a published change

Use `git revert <commit>` to create a new commit that reverses an earlier change without rewriting shared history.

## 26. Amend the latest commit

Use `git commit --amend` to correct the latest local commit; avoid amending commits that others may already have based work on.

## 27. Tag a release

Use `git tag -a v1.0.0 -m "First stable release"` to create an annotated tag for a milestone.

## 28. List and publish tags

Run `git tag --list` to inspect tags and `git push origin v1.0.0` to publish a selected tag.

## 29. Check repository remotes

Use `git remote get-url origin` to inspect the fetch URL and `git remote get-url --push origin` to inspect the push URL.

## 30. Fetch one branch

Use `git fetch origin feature/example` to retrieve a specific remote branch without merging it into the current branch.

## 31. Track a remote branch

Use `git switch --track origin/feature/example` to create a local branch that tracks the remote branch.

## 32. Delete a merged local branch

After confirming a branch is merged, use `git branch -d feature/example` to remove its local reference.

## 33. Delete a remote branch

After confirming the branch is no longer needed by collaborators, use `git push origin --delete feature/example`.

## 34. Find a commit by message

Use `git log --grep="keyword" --oneline` to search commit messages for a topic or change.

## 35. Find who changed a line

Use `git blame -L 10,20 path/to/file` to inspect the commit and author associated with a range of lines.

## 36. Inspect file history

Use `git log --follow -- path/to/file` to review a file's history, including many rename cases.

## 37. Check whitespace errors

Run `git diff --check` before committing to find trailing whitespace and conflict-marker issues.

## 38. Use a dry-run push

Run `git push --dry-run` to preview whether Git can push the current branch without updating the remote.

## 39. Set the default initial branch

Use `git config --global init.defaultBranch main` so newly initialized repositories start with the `main` branch name.

## 40. Configure commit identity

Use `git config user.name` and `git config user.email` to inspect the identity recorded in commits for the current repository.

## 41. Use a dry-run push

Run `git push --dry-run` to preview whether Git can push the current branch without updating the remote.

## 42. Set the default initial branch

Use `git config --global init.defaultBranch main` so newly initialized repositories start with the `main` branch name.

## 43. Configure commit identity

Use `git config user.name` and `git config user.email` to inspect the identity recorded in commits for the current repository.

## 44. Inspect Git configuration

Run `git config --list --show-origin` to see active settings and the files from which they are loaded.

## 45. Use a path-specific ignore rule

Add a specific generated path to `.gitignore`, then run `git check-ignore -v path/to/file` to see which rule matches.

## 46. Untrack a generated file

If a file is already tracked, use `git rm --cached path/to/file` after adding an appropriate ignore rule; this keeps the local copy.

## 47. Create a clean patch

Use `git diff > review.patch` to save unstaged changes as a patch that can be reviewed or shared.

## 48. Apply a patch

Use `git apply review.patch` to apply a patch to the working tree, then inspect the result with `git diff`.

## 49. Summarize repository changes

Use `git diff --stat` to get a concise summary of changed files and line counts.

## 50. Validate before pushing

Run tests, inspect `git status`, and review `git diff --staged` before pushing a change to a shared repository.

## 51. Inspect a file from another commit

Use `git show <commit>:path/to/file` to read a file exactly as it existed in a selected commit without checking it out.

## 52. Restore a file from a known commit

Use `git restore --source=<commit> -- path/to/file` to restore one path from a known revision, then review the resulting diff before staging.

## 53. Undo the latest local commit but keep changes staged

Use `git reset --soft HEAD~1` only for a commit that has not been shared; it moves HEAD while preserving the index and working tree.

## 54. Uncommit while keeping edits unstaged

Use `git reset --mixed HEAD~1` on local, unpublished history to remove the latest commit while retaining its file changes in the working tree.

## 55. Understand hard reset risks

`git reset --hard <commit>` moves the branch and discards tracked working-tree changes. Check `git status` and save needed work before using it.

## 56. Recover a moved branch with reflog

Run `git reflog` to inspect recent local HEAD movements, then use a recorded commit ID to recover work that is no longer on the current branch.

## 57. Locate a regression with bisect

Use `git bisect start`, mark a known-bad and known-good commit, test each suggested revision, and finish with `git bisect reset`.

## 58. Search tracked source files

Use `git grep "search-term"` to search tracked files at the current revision; add a path to narrow the search.

## 59. List files tracked by Git

Run `git ls-files` to list tracked paths and `git ls-files --stage` to inspect their index entries.

## 60. Preview ignored paths

Use `git status --ignored --short` to inspect ignored files and confirm generated artifacts are excluded as intended.

## 61. Compare changes word by word

Use `git diff --word-diff` to make small wording or documentation edits easier to review than a full line-based diff.

## 62. Inspect a commit's changed paths

Run `git show --stat --oneline <commit>` for a compact summary, or `git show --name-only <commit>` to list affected files.

## 63. Create and use a Git alias

Set a local shortcut with `git config alias.lg "log --oneline --graph --decorate --all"`, then run `git lg` to inspect branch history.

## 64. Prune stale remote-tracking branches

Run `git fetch --prune origin` to remove remote-tracking references for branches that no longer exist on the remote.

## 65. Rename a remote

Use `git remote rename origin upstream` when changing the name of a configured remote, then verify it with `git remote -v`.

## 66. Inspect branches already merged

Run `git branch --merged main` to identify local branches whose changes are reachable from `main`; verify before deleting any branch.

## 67. Preview untracked-file cleanup

Run `git clean -n` to preview which untracked files would be removed. Review the list before considering the actual cleanup command.

## 68. Understand Git worktrees

Use `git worktree add ../feature-worktree feature/example` to check out another branch in a separate directory without switching the current working tree.

## 69. Check worktree locations

Run `git worktree list` to see all linked working directories and the branch or commit checked out in each one.

## 70. Review submodule state

Run `git submodule status` to inspect the recorded commit for each submodule and identify uninitialized or mismatched checkouts.

## 71. Initialize submodules recursively

Use `git submodule update --init --recursive` after cloning a project that depends on nested submodules.

## 72. Create an annotated release tag

Use `git tag -a v1.1.0 -m "Release 1.1.0"` to attach a descriptive release marker to the current commit.

## 73. Verify a tag target

Run `git show --no-patch --decorate v1.1.0` to confirm which commit a tag identifies before publishing it.

## 74. Merge while preserving branch context

Use `git merge --no-ff feature/example` when a merge commit is useful to preserve the fact that a feature branch was integrated.

## 75. Preview an interactive rebase

Use `git rebase -i HEAD~3` to review and reorganize a few local commits; avoid rewriting commits already shared with collaborators.

## 76. Abort a conflicted rebase

If a rebase becomes unsafe or confusing, run `git rebase --abort` to return to the pre-rebase branch state.

## 77. Continue a resolved rebase

After resolving conflicts and staging the corrected files, run `git rebase --continue` to proceed with the rebase.

## 78. Check commit signatures

Use `git log --show-signature -1` to inspect signature information for the latest commit when commit signing is configured.

## 79. Validate repository object integrity

Run `git fsck --full` to check repository object connectivity and integrity; investigate reported problems before attempting repairs.

## 80. Inspect history as a graph

Use `git log --graph --oneline --decorate --all` to visualize branch relationships and understand how commits connect.
