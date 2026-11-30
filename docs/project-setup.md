# ForeSight roadmap project: setup

1. On a machine with a normal `gh` login: `gh auth refresh -s project,read:project`
2. `python3 scripts/create_project.py dry` to preview Start and Target dates (no network).
3. `PROJECT_NUMBER=4 python3 scripts/create_project.py run` (omit PROJECT_NUMBER to create a new project) creates the org project "ForeSight roadmap", links this repo,
   adds the `Start` and `Target` date fields, adds all roadmap issues and sets both dates. Safe to re-run.
4. Create views in the UI (the CLI cannot):
   - Roadmap layout: group by Milestone, date fields Start and Target.
   - Board layout: group by Assignee.
   - Table layout: filter `label:cross-track` to see handoffs.
5. Project Settings > Workflows > Auto-add to project, filter `repo:ForesightAfrica/.github is:issue`.

Start = max(phase start, latest Target among dependencies), capped at Target. These are estimates
derived from the roadmap, not commitments. A 0-day bar means the item is due the day its last
dependency lands, so there is no slack.
