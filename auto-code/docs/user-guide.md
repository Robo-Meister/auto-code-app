# Auto Code Pack — User Guide

## Install
Use Robo Connector Package Manager to install `packages/auto-code` or import as `.rappkg`.

## Run
Trigger workflow `auto-code-generate` with inputs: `repo_url`, `goal`, `path_scope` (optional).

## Review
A PR will be opened automatically; CI is triggered. Reviewer loop runs up to 3 rounds by default.
