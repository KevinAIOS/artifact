# Artifact: The Missing Object in Agent Work

Every piece of work fits in one sentence: who did it, how, with what tools, and to what.

Over the past two years, the agent ecosystem has standardized the first three: the doer is the agent, the how is a Skill, the tools plug in through MCP. The last part is still missing: the object. An agent writes a post, runs an account, edits some code, and none of these things has an identity in the system. They're scattered across transcripts, folders, and third-party platforms, and once the session ends they're hard to find again.

That missing object is the Artifact.

**Artifact = Name + Reference: a way for any human or AI to point at the same piece of work.**

An Artifact is anything in your work that can be identified and managed on its own. It needs only a Name, what people and models call it, and a Reference, how you get back to that exact thing later. It may not exist yet. It can be a file, a social account you run, or something abstract, like the gap between how a post was expected to perform and how it did.

A note on the name. In products like Claude Artifacts, an artifact is something the AI generated. Here, an Artifact is the thing the work is about. Identity comes first; content is optional.

![The same post, in two kinds of systems](images/main-figure-en.png)

## Why work needs an ontology

Ontology asks a plain question: what exists?

In current agent systems, the answer is the agent and its output stream. The work itself has nowhere to exist. A post is a chunk of text in some session. A headline is the second line of the third reply. They get produced, but the system never treats them as things.

Quine put it in four words: no entity without identity. You can only manage something if you can tell that what you see next time is the same thing.

Engineers know this under other names. Databases have primary keys, operating systems have file handles, the web has URLs, Git has commit hashes. Any system that manages things over time starts by giving them stable identities.

Agent work has no such identity, because agent systems organize everything by time. Outputs, edits, and feedback all go into one conversation, in order. Intermediate work does get feedback ("make the title shorter," "this plan won't work"), but what it refers to depends entirely on where it sits: it's about whatever came right before. When the session ends, position stops meaning anything. A second agent means a second conversation. And real-world feedback that shows up days later has no position in any of them.

Put bluntly: agent systems have a log, but no tables. Databases keep logs too, but they fold them into tables keyed by primary key, so you can ask what state a row is in right now. An agent system can only ask what was said in turn 37.

So we've been managing agents, when what needs managing is the work.

An Artifact does very little. It declares that a thing exists as a unit of work, and gives it a primary key.

This isn't a new idea. The Semantic Web tried to give everything a stable name twenty years ago and stalled because humans had to do the tagging. Today an agent can do it as a side effect of working.

## The minimal structure

The smallest possible Artifact:

```json
{ "name": "my newsletter", "ref": "art://123" }
```

Name and Reference are created together. A name with nothing behind it can't be found again.

The Reference is an identity, not an address. URLs change and files move, so `art://123` always means the same thing while the link behind it can change. The name can change too. What can't be lost is which thing the reference points to.

Artifacts can be real or virtual. A real one has content you can resolve: a path, an ID, a span of text, a link. A virtual one points at something a model can't produce, like an account or a person; it starts with a placeholder reference and gets bound to a real address later.

Granularity is up to you. A repo can be an Artifact, and so can one headline inside an article. If it can be pinned down reliably, it counts.

There's no runtime to install. An Artifact is an object abstraction, not an execution engine; it sits on the files, databases, and logs you already have.

## Properties

The protocol defines the key and nothing else. What you attach to an object is up to whoever uses it. Two properties come up most often, classes and signals, and neither is required.

The first is class. Once objects have identities, you can group them: every account in one view, every draft awaiting review in another. An object can belong to several classes. A class is a property of the object, not the object itself; the Artifact is always the thing.

The second is signal. Because an object's identity doesn't depend on the workflow that produced it, real-world feedback can still land on it after the agent is gone. A pull request can carry its post-merge test results. A landing page can carry its conversion rate. A social post can carry its likes and comments. Signals can come from an API, an MCP server, or a tool the agent registers itself. Whether the agent did well is then judged by outcomes, not by its own report.

Push signals one step further and you get rewards.

Reinforcement learning has moved fastest in math and code, where results can be checked automatically. Most work has no such verifier. Say a film studio needs promo copy for a new release. A model can't tell which version is better, and asking another model to judge just moves the guess somewhere else. The real answer is out in the world: the likes, comments, and shares once it's posted.

That feedback trickles in over days, long after the agent that wrote the copy has exited, and without a stable identity nobody knows which version it belongs to. With Artifacts, each version is an object, signals attach as they arrive, and every output ends up paired with what happened to it in the real world. Optimization finally has ground truth to work with.

Beyond classes and signals, you can attach status, owner, deadline, version, cost, or anything your domain needs. The protocol doesn't presume or require any of them.

## Before, during, after

Creating an object, noticing it, and registering it are separate events. A post can be recognized as an Artifact a week after it's written, or have an identity before anyone starts. There's no register-before-you-work rule.

Before the work, the object is expected. It has an identity before it exists, so you can track what was promised. More importantly, work can be handed off. Define a class up front, say "needs design" or "needs human sign-off," and decide who owns it. When an agent hits a task it isn't good at, it creates an object of that class, usually a virtual one with a name and a placeholder, attaches notes, and keeps going. Whoever owns the class, agent or human, queries for it and picks it up. Planning and execution come apart.

What gets handed over is an object, with its state and history attached. The previous agent's decisions live on the object, not in its conversation, so nothing is lost and nobody rereads the context.

During the work, objects are taking shape. An agent that knows which classes exist can file what it produces as it goes. Intermediate work gets a name the moment it appears, so feedback lands right away, and you can see progress by looking at the objects instead of scrolling the transcript. Instructions can live on objects too: an account's voice or a house style, read whenever the agent touches it.

After the work, the objects already exist. Agents work freely, and the objects get recognized later from logs, files, and external platforms. Boundaries can be redrawn: split an article into headline and body, or group ten articles into a series. What gets reviewed is the result itself, not the agent's account of it.

One more thing follows: a conversation is a line ordered by time, but objects can be laid out by class, status, or signal. Boards, tables, and timelines become views of the work, and an existing board or CRM can be one of them.

## Using it

Artifact ships as an open-source Skill: https://github.com/KevinAIOS/artifact. Install it in Claude Code or Codex, and the model learns what an Artifact is and gets four operations: create or update an object, resolve one by reference, attach properties, and query by name, reference, or property.

Only a short list of class names stays in context; objects are queried when needed. A Skill tells the agent what it can do. An Artifact tells it what the work looks like right now.

How signals get collected, what properties are called, what views look like: that's left to developers. Once it's installed, the easiest first step is to have your agent read through your project history and ask it: what in here deserves to be managed on its own?

## Closing

Back to the sentence we started with. Who does the work, how, and with what tools will all keep changing. Agents get replaced, Skills get rewritten, MCP connects to new services. The thing being worked on should stay.

Artifact doesn't say how work should be done or what goes inside an object. It standardizes one thing: how any human or AI points at the same thing.
