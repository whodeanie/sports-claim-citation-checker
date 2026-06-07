# Sports Claim Citation Checker PRD

## Product
A verification boundary for factual sports claims.

## Goals
- Match subject, metric, value, and time window against source records.
- Prefer authoritative sources.
- Reject unsupported claims before generation or publication.

## Architecture
```mermaid
flowchart LR
 A[Structured claim] --> C[Claim matcher]
 B[Source records] --> C
 C --> D[Verified, review, or reject]
```
