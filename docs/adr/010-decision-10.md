# ADR-010

Context: SouqSphere scale decision #10 (sellers).
Decision: event-driven service boundary with Postgres source of truth and idempotent consumers.
Consequences: independent deploys, replayable events, eventual consistency in read models.
