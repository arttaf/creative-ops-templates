# Creative Ops Templates

Documented creative-operations workflows, ready-to-use templates, and two small scripts. Built to help creative teams run projects with clear briefs, fast reviews and clean handoffs.

## Who it is for
- In-house creative teams that need a repeatable way to work
- Solo creative leaders running multiple projects at once
- Founders and marketing leaders setting up a creative function

## How to use it
1. Pick a workflow from `/workflows` and follow the steps.
2. Copy the matching template from `/templates` into your project.
3. Adopt the naming convention in `/docs/naming-convention.md`.
4. Use the scripts to scaffold projects and check filenames.

Change anything to fit your team. The structure is the point; the details are yours.

## Index

### Templates
| File | Use it to |
|---|---|
| [creative-brief](templates/creative-brief.md) | Define objective, audience, deliverables and approvers |
| [project-kickoff](templates/project-kickoff.md) | Align roles, timeline and risks |
| [review-and-approval-process](templates/review-and-approval-process.md) | Run feedback rounds and record approval |
| [asset-handoff-checklist](templates/asset-handoff-checklist.md) | Deliver assets complete and documented |
| [weekly-creative-standup](templates/weekly-creative-standup.md) | Run a 20-minute weekly sync |
| [post-project-retro](templates/post-project-retro.md) | Learn and improve the process |

### Workflows
| File | Covers |
|---|---|
| [intake-to-brief](workflows/intake-to-brief.md) | From raw request to signed-off brief |
| [review-and-approval-loop](workflows/review-and-approval-loop.md) | From draft to approved work |
| [asset-handoff](workflows/asset-handoff.md) | From approval to delivered assets |

### Docs
- [naming-convention](docs/naming-convention.md)

### Scripts
Python 3, standard library only.

## Usage

Scaffold a project folder from the templates:

```
python3 scripts/new_project.py "Spring Launch" --dest ./projects
```

Creates `projects/<date>_spring-launch/` with `brief/`, `work-in-progress/`, `review/`, `final/`, `archive/`, and every template copied into `brief/` with the project name filled in. Optional `--date YYYY-MM-DD`. Refuses to overwrite an existing folder.

Check filenames against the naming convention:

```
python3 scripts/asset_naming_check.py ./projects/2026-12-14_spring-launch/final [--recursive]
```

Prints PASS or FAIL per file with the reason. Exits 1 if any file fails, so you can run it in a pre-handoff step.

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
MIT. See [LICENSE](LICENSE).

---

Created by Ryan Taffe / [TheCr8v](https://thecr8v.com). Let's build what's next.
