# Revshield

Domain language for campaign budget decisions: which ads to fund, where to run them, and how much to spend, using only evidence available at each case's cutoff.

## Language

**Campaign**:
One of 30 client campaigns sharing a brief: goal, target audience, qualifying outcome, budget, and deadline.
_Avoid_: Client program, brand push

**Case**:
One marketing request and its single budget decision, with its own cutoff (`as_of`), objective, and secondary limit.
_Avoid_: Request, ticket, question

**Scope**:
One placement context within a Case: the delivery dimensions (country, region, audience, platform, placement, device, language, age band) plus eligibility and spend cap.
_Avoid_: Market, placement (alone)

**Delivery**:
One recorded run of an ad variant in a Scope on a date, with impressions, engagement, and spend.
_Avoid_: Flight, run

**Ad variant**:
One creative version identified by `ad_id`, belonging to a client campaign or to a peer.
_Avoid_: Ad (ambiguous campaign vs. variant)

**Qualifying outcome**:
The single success event a Case counts toward its primary metric, counted once per eligible customer or unit as the brief defines.
_Avoid_: Conversion

**Confirmed**:
Evidence reported and settled by the Case cutoff. Only confirmed evidence counts as performance.
_Avoid_: Final, actual

**Pending**:
Evidence expected, or reported but not settled, by the cutoff. Pending evidence never counts as confirmed performance.
_Avoid_: Late, partial

**Unavailable**:
No usable value at the cutoff, because a report is missing or a denominator is zero.
_Avoid_: Missing (alone)

**Primary metric**:
The metric a Case optimizes under its objective: cost per qualifying outcome, net value, or confirmed outcome count.
_Avoid_: KPI, main metric

**Secondary metric**:
The metric carrying the client's limit (operator plus threshold) that every funded placement must satisfy.
_Avoid_: Guardrail metric

**Peer ad**:
An ad from a similar company, not part of the client campaign. A source of creative ideas, and a benchmark only when goal, audience, and measurement window are comparable.
_Avoid_: Competitor ad

**Comparison**:
A controlled contrast of two variants. A single creative element earns credit only when the comparison holds audience, placement, and offer fixed.
_Avoid_: Experiment (for completed contrasts)
