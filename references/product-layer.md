# Product layer (load on demand)

Do **not** inject this file every turn. Read it only when the user talks about value, class or signal recipes, scanning history, or binding real-world feedback, or when the model needs preset framing.

## Value (short)

Help the user turn scattered work objects into Artifacts that can be pointed at, carry properties, and be checked against real-world feedback, so that they can:
- declare what to manage before the work, attach as they go during the work, and backfill or classify from traces after the work;
- optionally scan project history for high-value objects worth managing (assistive; don't make every decision for the user);
- use **class** as a grouping view, and **signal** to attach real-world readings, giving the model the initiative to wire up an API, MCP server, or a reading tool it registers itself.

## Preset property: class

- **What it is**: a grouping label, the name for a kind of managed object (account, post, customer…). One object can carry several classes.
- **What it isn't**: the thing itself. The thing is the Artifact.
- **How**: write `class` with `attach_ontology`; list and search with `query_artifacts`. The short class-name list is injected by code each turn; instances are not.
- **If the user hasn't declared any**: suggest, or attach a sensible class first; the user can change the rules in natural language.

## Preset property: signal

- **What it is**: an observation attached to an Artifact (often via its class): what to collect, how to get a reading, when it's worth looking at. The result is time-varying feedback, not a fixed static field.
- **One-shot, not hard-coded**: the model can choose a platform API, an MCP server, or register a tool that reflects the signal. The skill does not prescribe one integration or a field schema.
- **How**: still `attach_ontology` / `query_artifacts`; fetching the actual numbers goes through whichever external tool the model picked.

## Scope of this file

Keep the product layer short. When details or examples are missing, ask the user; don't grow this file into a second protocol.
