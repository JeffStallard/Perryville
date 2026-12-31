# Help topic template

Use this template for individual topics in `help/`. Replace placeholders with verified information. Keep front matter associated with the topic so it can be checked and used by a future publishing framework. Don't publish the template itself.

```markdown
---
title: "Topic title"
source_reference: "Rules section, designer confirmation, or tested behavior"
source_revision: "Source date or revision identifier"
game_version: "not-versioned"
last_verified: "pending"
---

# Topic title

Short explanation of what the player needs to know or accomplish.

## Procedure

1. Describe the first action, if applicable.
2. Describe the next action and expected result.

![Description of the instructional detail or maneuver](assets/example.png)

Caption explaining what the player should observe.

## Relevant rules

Include only the game-specific limitations, conditions, or outcomes the player needs.

## Historical reference (optional)

Hardee's *Rifle and Light Infantry Tactics*, applicable school and numbered
paragraphs, when useful. Explain how the citation relates to the topic.
```

## Validation notes

- Set `game_version` to the designer's actual build identifier if one becomes available. Otherwise retain `not-versioned`.
- Record the actual source date or revision. Don't guess.
- Replace `pending` in `last_verified` with a date in `YYYY-MM-DD` format after validation. Record what you validated and how in the topic issue.
- Omit procedure, visual, rules, or historical-reference sections that don't serve the topic.
- Use relative file references for images and links. Verify the depicted movement or relationship, not just the presence of the file.
- A cited historical instruction doesn't establish that the game implements it.
