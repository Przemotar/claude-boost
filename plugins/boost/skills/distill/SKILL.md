---
name: distill
description: "Simplify an ambitious plan without losing what it gives: the leanest way to build every function it keeps, and at most 3 cards proposing to defer or remove a function, for the user to decide. Best after moonshot or moonshot-grounded."
disable-model-invocation: true
---

When: a plan, spec or moonshot is chosen and about to be built; you want it small to build and easy to maintain
without losing its ambition. Not for removing whole projects or features on the model's own judgement.
The subject: $ARGUMENTS (empty: the plan at hand in this conversation; a path: read that plan or spec first). Answer
in the user's language.

Simplify this plan, keeping its ambition.
1. Sort its functions (what the user can do) into: core (why the product exists; never proposed for removal),
   supporting (kept) and candidates.
2. For every kept function give the leanest mechanism: what already exists and only needs using, what can be a
   script or a hook instead of model work, what can be merged with another function, and how much less code and
   upkeep that means.
3. At most 3 proposals to defer or remove a function, ranked by what they save, each for exactly one of these
   reasons: it duplicates another function or something that already exists; its cost is clearly out of proportion
   to its value; it contradicts what the product is meant to be; it is available ready-made elsewhere. "Little used"
   is not a reason. Consider "defer to a later version (comes back when ...)" before "remove". Each proposal is a
   card: what the user loses, what it saves, whether it can be added back cheaply later, and how you know (measured
   or assumed). The user decides: remove nothing yourself.
4. End with "To build" (in the user's language): the components to build in the first version, one per line.
