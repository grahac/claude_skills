# ICP and Panel

## Build the ICP

### Sources (read in this order, stop when the picture is clear)

1. Anything the user said in this conversation about who the product is for
2. `README*`, `CLAUDE.md`, `AGENTS.md`: product description sections
3. Landing, home, and pricing pages: find routes or templates named `home`, `landing`, `index`, `pricing`, `plans`, `about`
4. Plan and tier definitions in code (feature flags per plan, Stripe price config)
5. Onboarding and signup flows: what they ask the user tells you who they expect
6. `docs/`: product docs, specs, brainstorms

Do not pull from CRM, email, meeting transcripts, or analytics unless the user names that source for this purpose.

### `docs/icp.md` template

```markdown
---
status: draft
updated: YYYY-MM-DD
---
# ICP: <Product>

<One sentence: what the product does, for whom.>

## Segments

### S1: <Segment name> (share: 50%)
- **Who:** role, context, company size or life stage
- **Jobs to be done:** what they hire the product for
- **Pains today:** what's broken for them without it
- **Current alternative:** what they use or do instead
- **Success looks like:** how they'd judge the product worked
- **Tech comfort:** low | medium | high
- **Evidence:** file paths or statements this was inferred from

### S2: ...

## Not our ICP
- <Who the product explicitly isn't for, so the panel doesn't drift toward them>

## Open questions
- <Every guess you made that the user should check>
```

Rules:
- 2 to 5 segments. Shares sum to 100 and reflect who the product serves, not the size of the market.
- Every segment needs at least one line of evidence. A segment with no evidence goes under Open questions, not Segments.
- Keep the whole file under about 80 lines. The user has to be able to review it in a minute.

## Generate the panel

### Allocation

30 personas total. Allocate by segment share and round. Every segment gets at least 3. Adjust the largest segment so the total is exactly 30. Number personas P01 to P30 in segment order.

### Diversity (check before writing)

Within each segment:
- About half **new** (first time seeing the product) and half **existing** (used the old behavior, will notice changes)
- A spread of tech comfort
- At least one skeptic, one person in a hurry who skims, and one power user

Across the whole panel:
- At least 3 with accessibility needs, at least one each of: screen reader, low vision or high zoom, keyboard-only or motor
- At least 5 primarily on mobile
- A range of ages, contexts, and attitudes. Fictional names only. No real people.

### `docs/usability-panel/personas.md` format

```markdown
---
icp_sha: <sha256 of docs/icp.md at generation time>
generated: YYYY-MM-DD
---
# Usability Panel (30 personas)

## S1: <Segment name>

### P01 · <Name>, <role/context>
- **Goal with the product:** ...
- **Familiarity:** new | existing since <when>, uses it <how often>
- **Tech comfort:** low | medium | high
- **Device:** desktop | mobile | tablet, <browser or OS if it matters>
- **Patience and triggers:** what makes them give up
- **Accessibility:** none | <need>
- **Habit:** one specific behavior (reads every word, never reads tooltips, opens everything in new tabs)
```

At most 8 lines per persona. Make them specific enough to disagree with each other.
