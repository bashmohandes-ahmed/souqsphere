# ADR-012

Context: SouqSphere scale decision #12 (recommendations).
Decision: event-driven service boundary with Postgres source of truth and idempotent consumers.
Consequences: independent deploys, replayable events, eventual consistency in read models.
