# Perryville documentation pipeline

## Purpose

Develop concise, visually driven online help for *Touched with Fire: Perryville*. The documentation describes the implemented game accurately, uses historical doctrine as a reference when appropriate, and remains synchronized with changes to gameplay.

## Shared pipeline

This project follows the [shared documentation lifecycle and editorial governance](https://github.com/JeffStallard/Documentation-Pipeline/blob/c68525694a14ed3f816f7d90d39385ee4cd829f6/Documentation/Lifecycle.md). Its QA workflow calls the reusable workflow in that repository at an immutable commit SHA. Project-specific scan paths, editorial and Markdown configuration, QA review issue, publishing workflow, and branch governance remain local.

To upgrade the common QA implementation, update the pinned SHA in `.github/workflows/documentation-qa.yml` on `content`. Review the resulting reports and the project build before merging. The project-specific process below supplements the shared baseline.

## Branches and content locations

| Branch | Purpose |
| --- | --- |
| `content` | Permanent authoring and staging branch. Commit new topics, revisions, approved visuals, and pipeline changes here. |
| `main` | Approved production source. Merge changes through pull requests. GitHub Actions publishes them. |

Don't delete `content` after merging. Before beginning a new authoring cycle, merge any newer changes from `main` back into `content`.

| Location | Purpose |
| --- | --- |
| `help/` | Markdown help topics and their relative visual assets (renderer pending). |
| `Documentation/` | Pipeline, topic template, and documentation-process guidance. |
| `references/` | Optional approved historical or gameplay references. Don't upload material that's not authorized for public distribution. |
| `explorer/` | Existing public Repository Explorer application. |
| `scripts/` and `.github/workflows/` | Tests, QA reporting, and publishing automation. |

> [!WARNING]
> Perryville is a public repository. Drafts committed to `content` are publicly readable on GitHub even though they aren't published to the player-facing site. Don't commit confidential game materials, credentials, or unapproved sources.

## Publishing lifecycle

### 1. Plan

Create or update the corresponding issue in the [Perryville Online Help project](https://github.com/users/JeffStallard/projects/5) (requires project access; excluded from public link checking). Identify the audience, purpose, affected gameplay mechanics, related topics, and visuals that will explain the mechanic better than prose.

### 2. Analyze the source

Identify the relevant rule, the source revision or date, and how the rule is implemented in the game. Use the designer's rules and game behavior as sources for gameplay instructions. Use Hardee's original drill manual as a historical source, when appropriate; distinguish historical doctrine from game-specific mechanics.

Where sources and the game disagree, record the discrepancy in the issue and ask the designer to clarify it. Don't silently convert historical doctrine into a statement about game behavior.

### 3. Author and illustrate

Author on `content`, using the [topic template](Topic-template.md) as a starting point. Keep topics short, task-oriented, and independently linkable. Prefer annotated diagrams, sequential illustrations, or animations when those communicate a formation, movement, or mechanic more clearly than text.

Keep editable illustration sources where appropriate, use meaningful file names, write alternative text for instructional images, and include captions and labels. AI may assist with research organization, drafting, editing, and visual production; the writer retains editorial control and checks the results against the source.

### 4. Review automated checks

The **Documentation Quality Assurance** workflow runs on pushes to `content`, pull requests targeting `main`, and manual dispatch. It examines Markdown in `Documentation/` and `help/`.

| Check | Purpose |
| --- | --- |
| Vale (Microsoft style) | Editorial consistency and clarity. Findings are advisory; historical and game-specific terminology may require exceptions. |
| Lychee | External HTTP/HTTPS hyperlinks. |
| Markdownlint | Markdown source conventions. |
| Topic and visual-reference checks | Required traceability fields on help topics, inline local Markdown links and image paths, and nonempty instructional image alternative text. |

The automated findings are advisory. They don't verify the meaning of an illustration, confirm gameplay behavior, establish historical accuracy, or prove that the future rendered help builds. Reference-style links, framework-specific Markdown extensions, rendered internal anchors, and actual game integration require additional validation when the publishing format is selected.

Each run produces a consolidated report in its Actions summary and a downloadable artifact retained for 30 days. Automation also appends the report to the [permanent QA review log (issue #18)](https://github.com/JeffStallard/Perryville/issues/18) and reopens that issue if it's closed. Same-repository pull requests and content pushes write to the log; external fork pull requests do not.

Read all reports for the relevant commit, correct meaningful findings on `content`, and review subsequent reports. Manually close the permanent log to acknowledge the outstanding reports before publishing. A closed review log is an acknowledgment, not enforced proof that every warning has been resolved.

If a QA tool fails to generate a report, inspect its job log and resolve the setup problem or explicitly record the limitation before merging.

### 5. Review and validate

Create a pull request with `content` as the compare branch and `main` as the base. Confirm the latest build and QA reports apply to the current revision.

Manual review must address:

- Technical correctness: verify instructions against the implemented game, not just the design rules. Where possible, reproduce the relevant behavior and obtain designer confirmation of uncertain mechanics.
- Historical correctness: verify the citations and distinguish historical accuracy from simulation choices.
- Writing: clear terminology, concise prose, prerequisites, and expected outcomes.
- Visual accuracy: verify formations, relative positions, directions, sequence and labels against the rules and the game; check readability, accessibility, and alternative text.
- Navigation: topic organization, cross-references, links, and assets.
- Rights and confidentiality: confirm every published source, screenshot and illustration is suitable for public distribution.
- Build: verify the existing Explorer build succeeds. Once a player-help renderer is selected, require its build and internal-link checks as well.

Record unresolved discrepancies as issues. Don't claim a topic was game-verified if the game or relevant build was unavailable.

### 6. Merge and publish

Merge reviewed content through a standard merge commit to `main`; keep the permanent `content` branch.

The existing **Build and publish Perryville Explorer** workflow validates the Explorer, builds its public fallback data snapshot, and publishes it to [GitHub Pages](https://jeffstallard.github.io/Perryville/). It runs on pushes to `main`, pull requests targeting `main` (validation only), a daily scheduled snapshot refresh, and manual dispatch. The public Explorer also requests live repository data at runtime. Ordinary issue updates don't rebuild the site; the scheduled and manual refreshes keep the fallback available.

The player-facing publishing path is planned as `/Perryville/help/`. The actual renderer and game integration requirements aren't yet confirmed. Once they are, extend the existing Pages workflow to assemble the Explorer and rendered help together in one deployment artifact; don't replace the Explorer with a help-only artifact.

### 7. Verify production

After a successful deployment, test the published Explorer and, once available, the help site. Check navigation, search, internal and external links, visuals, readability, and accessibility. Test the game's help entry points when integration is supported. Record the deployment revision, any defects, and validation results in the relevant issue. Close the issue once verified; make corrections on `content` and repeat the review process.

### 8. Maintain and synchronize

Review rule changes, designer feedback, and game changes for affected topics. Track source revisions and validation dates, preserve editorial and technical review history, and retire or revise obsolete topics.

## Conditional game-version tracking

Documentation is version-controlled in Git independently of the game's version control.

| Game version availability | Procedure |
| --- | --- |
| No stable game version or build identifier | Record the dated source rules revision and validation date. Use `not-versioned` for the game version; don't invent an identifier. |
| Game version or build identifiers become available | Record the actual applicable game version or build in topic metadata and review records. |
| Gameplay or a game version changes | Identify affected topics, review the differences with the designer, update relevant text and visuals, validate against the applicable build, then republish. |

This doesn't require the designer to implement version control now. Automated synchronization is deferred until a dependable game-version or change-reporting mechanism exists.

## Governance

- Protect `main` with pull-request and successful Explorer `build` check requirements. Block force pushes and restrict deletion. A sole-writer infrastructure change doesn't require another approving reviewer, but gameplay and historical review remain explicit manual checkpoints.
- Treat the QA log as an editorial acknowledgment record, not a substitute for designer verification.
- Retain issue, commit, pull-request, and QA history for traceability.
- Maintain this pipeline on `content` and publish revisions through pull requests.
