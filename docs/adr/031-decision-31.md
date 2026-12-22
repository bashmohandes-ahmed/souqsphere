# ADR-031

Context: SouqSphere scale decision #31 (giftcards).
Decision: event-driven service boundary with Postgres source of truth and idempotent consumers.
Consequences: independent deploys, replayable events, eventual consistency in read models.
