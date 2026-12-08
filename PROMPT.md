Act as a  software developer working in the existing `job-feed-starter` workspace in this IDE. The project is a small Python job feed with 325 fictional job posts.

Your task is to inspect, fix, and extend the project—not just describe a solution. Work within the existing project structure and conventions, preserve unrelated user changes, and verify your work before finishing.

## Goals

### 1. Understand the project and reproduce the failures
- Inspect the repository structure, dependency files, application code, tests, and current Git status before making changes.
- Read `ISSUE.md` completely and use it to understand the intended behavior and reported problems.
- Do not assume the issue is limited to the visible test failures; follow the evidence in the issue and code.
- Check whether dependencies are already installed. Install `pytest` only if it is missing, then run:
  `pytest -q`
- Record which tests fail and why. The task describes three failing tests; confirm the actual result rather than assuming it.

### 2. Fix the existing bugs
- Fix the application code so the supplied tests pass.
- Do not edit, remove, skip, weaken, or otherwise alter the supplied tests.
- Avoid unrelated refactoring or behavior changes.
- Preserve existing public function names and interfaces unless the issue clearly requires otherwise. Hidden tests may depend on them.

### 3. Implement the Backend track
Add this function to `jobfeed/feed.py`:

`search(jobs, city=None, role_contains=None, fresher_only=True)`

Requirements:
- Match the signature exactly, including defaults and parameter names.
- Inspect the existing job data and feed code to determine the correct field names and meaning of “fresher” before implementing the function.
- Support optional city filtering and role substring searching, and apply fresher-only filtering when `fresher_only` is true.
- Choose matching behavior consistent with the project’s existing conventions and issue requirements. In particular, avoid assumptions about case sensitivity, missing fields, or data types unless the code or issue establishes them.
- Preserve the input data and return an appropriate collection of matching jobs in the format expected by the existing code.
- Keep the function suitable for hidden tests, including calls that omit optional arguments.

Expose the search as an HTTP endpoint:
- Add `GET /jobs` with support for `city` and `q` query parameters. For example, `/jobs?city=Pune&q=analyst` should filter by city and role.
- Map the HTTP `q` parameter to `role_contains` when calling `search`.
- Determine how the API should handle the fresher-only default from the function signature and existing project behavior; keep the endpoint behavior consistent and document any necessary choice.
- Reuse the web framework already present in the project if there is one. If no framework exists, choose the simplest suitable option, add only the necessary dependency, and document how to run the service.
- Return a clear, predictable response format, and handle invalid or missing query parameters consistently with project conventions. Do not silently hide unexpected server errors.

### 4. Document the work
Create `NOTES.md` containing at most 10 lines. Briefly state:
- What was broken.
- What you changed, including the search function and endpoint.
- What you threw away or deliberately did not change.
- Any assumptions or setup/run instructions that are important.

Keep the notes concise and factual; do not claim behavior or validation that you did not verify.

### 5. Verify the result
- Run `pytest -q` after your changes and report the exact outcome, including the number of passed and failed tests.
- If the project has relevant lint, type-check, or build commands, run the smallest appropriate checks for your changes.
- Add or update tests only when necessary to cover newly introduced behavior. Never change the supplied tests.
- If a command fails because a dependency or tool is missing, explain that and only install what is needed.
- Do not report a check as successful unless it completed successfully.

### 6. GitHub and deployment
- Inspect Git remotes and repository status before attempting to publish anything.
- Push to a public GitHub repository only if an appropriate repository and remote are already configured and the available credentials authorize the push.
- Do not publish private data, credentials, secrets, or unrelated user changes. Do not create a public repository or change repository visibility without authorization.
- Deploy only if a suitable deployment target and credentials are already available. Do not invent a deployment configuration or claim deployment succeeded without verifying it.
- If pushing or deployment is not possible, explain exactly what is missing and what action is needed from the user.

## Working constraints
- Make small, focused changes that solve the stated problem completely.
- Follow the project’s existing formatting, naming, and dependency conventions.
- Do not overwrite or revert unrelated work in the workspace.
- Keep all existing function names intact, and preserve compatibility for hidden tests.
- Ask for clarification only if an important behavior or permission cannot be safely determined from the repository and task.
- At completion, summarize the changes, list the validation results, and state clearly whether the work was pushed or deployed.
