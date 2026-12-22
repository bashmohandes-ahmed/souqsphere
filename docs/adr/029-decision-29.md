# ADR-029

Context: SouqSphere scale decision #29 (subscriptions).
Decision: event-driven service boundary with Postgres source of truth and idempotent consumers.
Consequences: independent deploys, replayable events, eventual consistency in read models.
