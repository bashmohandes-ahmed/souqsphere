# ADR-007

Context: SouqSphere scale decision #7 (orders).
Decision: event-driven service boundary with Postgres source of truth and idempotent consumers.
Consequences: independent deploys, replayable events, eventual consistency in read models.
