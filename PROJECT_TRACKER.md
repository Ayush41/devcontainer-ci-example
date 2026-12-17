
# Dev Container CI Example — Project Tracker

> Tracking implementation, testing, and documentation progress.

**Project:** devcontainer-ci-example  
**Status:** In Progress  
**Started:** 2026-12-17

---

## 1. Repository Setup

- [x] Create public GitHub repository
- [x] Add repository description
- [x] Initialize README.md
- [x] Select MIT License
- [x] Add Python .gitignore
- [x] Add repository topics
- [x] Review initial repository structure

## 2. Sample Application

- [x] Create Python sample application
- [x] Create application tests using Pytest
- [x] Add requirements.txt
- [x] Verify tests run locally
- [x] Add appropriate Python package structure

## 3. Dev Container Configuration

- [x] Create .devcontainer/devcontainer.json
- [x] Create .devcontainer/Dockerfile
- [x] Configure Python development environment
- [x] Configure required dependencies
- [ ] Build the container locally
- [ ] Start the container successfully
- [ ] Execute tests inside the container
- [ ] Verify reproducibility of the environment

## 4. GitHub Actions Integration

- [x] Create .github/workflows/ci.yml
- [x] Configure repository checkout
- [x] Integrate devcontainers/ci
- [x] Build Dev Container in GitHub Actions
- [ ] Execute tests inside the container
- [ ] Test workflow on push
- [ ] Test workflow on pull request
- [ ] Verify workflow failure when tests fail

## 5. Container Caching and Publishing

- [ ] Configure GitHub Container Registry (GHCR)
- [ ] Configure registry authentication
- [ ] Configure image caching
- [ ] Implement conditional image publishing
- [ ] Verify image publishing on main branch
- [ ] Verify cached image reuse on subsequent builds
- [ ] Document caching and publishing behaviour

## 6. Azure Pipelines Integration

- [x] Create azure-pipelines.yml
- [x] Configure Azure Pipelines environment
- [ ] Integrate Dev Container build task
- [ ] Execute tests inside the container
- [ ] Configure registry authentication
- [ ] Test pipeline execution
- [ ] Document Azure Pipelines setup

## 7. Documentation

- [x] Complete README.md
- [ ] Document prerequisites
- [ ] Document local development instructions
- [ ] Document GitHub Actions integration
- [ ] Document Azure Pipelines integration
- [ ] Explain container caching
- [ ] Explain image publishing
- [ ] Add successful workflow screenshots
- [ ] Verify all documented commands

## 8. VS Code Documentation Contribution

- [ ] Review existing Dev Container documentation
- [ ] Review existing devcontainers/ci documentation
- [ ] Check for related issues and discussions
- [ ] Open documentation enhancement issue in microsoft/vscode-docs
- [ ] Receive maintainer feedback
- [ ] Finalize proposed documentation scope
- [ ] Prepare documentation changes
- [ ] Submit documentation PR
- [ ] Address maintainer feedback
- [ ] Get PR reviewed and merged

---

## Implementation Log

Use this section to record significant changes.

| Date | Component | Change | Status |
|---|---|---|---|
| 2026-12-17 | Repository | Created repository | Completed |

### Notes

- Record important implementation decisions.
- Document problems encountered and how they were resolved.
- Link relevant commits or pull requests.
- Only mark testing tasks complete after verifying them.

---

## Completion Criteria

The project is considered technically complete when:

- [ ] Dev Container builds successfully.
- [ ] Tests execute successfully inside the container.
- [ ] GitHub Actions workflow passes.
- [ ] Container caching and publishing are verified.
- [ ] Azure Pipelines workflow passes.
- [ ] Documentation accurately reflects tested behaviour.

The documentation contribution is a separate milestone and depends on maintainer feedback.
