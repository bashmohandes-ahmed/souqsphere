# ADR-038

Context: SouqSphere scale decision #38 (users).
Decision: event-driven service boundary with Postgres source of truth and idempotent consumers.
Consequences: independent deploys, replayable events, eventual consistency in read models.
