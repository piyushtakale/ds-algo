# HLD Track (High-Level Design)

SDE3 is the target. This track is the working copy of the high-level curriculum. `master_system_design_lld_curriculum_index.md` stays as the source snapshot; study from this file.

## Objective

Be able to design the **10 frequent systems** from scratch and defend the trade-off at SDE3 depth, with **3 extra designs** for range. The other 7 problems stay in the bank for a mock that asks for them.

Two layers run together:

1. **Scheduled curriculum.** Beginner modules M.01–M.20 in Weeks 1–4. Intermediate modules M.21–M.46 from Week 4 through Week 15.
2. **Problem bank.** The same 20 problems as before (10 frequent + 10 unique), with a reading source on every topic.

Expert modules M.47–M.73 are listed at the bottom and are **not scheduled**. Open one only when a mock exposes that exact gap.

## Where to read

Each module in the tables below has its own link. **Tutorial** opens that module on [System Design Tutorial](https://systemdesigntutorial.com/). **AlgoMaster** opens the closest lesson in the [AlgoMaster system design course](https://algomaster.io/learn/system-design/course-roadmap). A module with only a Tutorial link has no matching AlgoMaster lesson.

After you have attempted a full design, use your copy of [System Design Interview, Alex Xu, Vol 1](file:///Users/piyushtakale/Developer/worksutra/techbook/System%20Design%20Interview%20by%20Alex%20Xu%20vol%201.pdf). The chapters that match a problem are named on that problem. Chapters 1–3 are the scale-up walk, the estimation chapter, and the interview framework. Gaurav Sen and ByteByteGo are the short video refresh.

## Weekly target

- **Wednesday (3–4 hrs):** the design or concept session in the 16-week schedule
- **Friday (first 60–75 min):** that week’s module cluster, then the AI task
- **Weeks 1–4:** finish beginner modules; 2 full designs (URL shortener, notification) plus the image-app walkthrough
- **Weeks 5–12:** one full design each Wednesday; intermediate modules on Friday
- **Weeks 13–15:** three unique designs, and the remaining intermediate modules
- **Week 16:** food-delivery mock at SDE3 depth. No new expert topics.

---

## Scheduled curriculum

### Beginner (M.01–M.20) — required, Weeks 1–4

| Module | Topic | Read | Week | Day |
|--------|-------|------|------|-----|
| M.01 | What a system is | [Tutorial](https://systemdesigntutorial.com/m01-what-is-a-system) · [AlgoMaster](https://algomaster.io/learn/system-design/what-is-system-design) | 1 | Wednesday |
| M.02 | Client–server | [Tutorial](https://systemdesigntutorial.com/m02-client-server) · [AlgoMaster](https://algomaster.io/learn/system-design/client-server-architecture) | 1 | Wednesday |
| M.03 | HTTP and HTTPS | [Tutorial](https://systemdesigntutorial.com/m03-http-https) · [AlgoMaster](https://algomaster.io/learn/system-design/http-https) | 1 | Wednesday |
| M.04 | REST APIs | [Tutorial](https://systemdesigntutorial.com/m04-rest-apis) · [AlgoMaster](https://algomaster.io/learn/system-design/rest-api-design) | 1 | Wednesday |
| M.08 | Latency vs throughput | [Tutorial](https://systemdesigntutorial.com/m08-latency-throughput) · [AlgoMaster](https://algomaster.io/learn/system-design/latency-vs-throughput) | 1 | Friday |
| M.09 | Vertical vs horizontal scaling | [Tutorial](https://systemdesigntutorial.com/m09-scaling) · [AlgoMaster](https://algomaster.io/learn/system-design/scalability) | 1 | Friday |
| M.19 | Reading architecture diagrams | [Tutorial](https://systemdesigntutorial.com/m19-architecture-diagrams) | 1 | Friday |
| M.05 | SQL vs NoSQL | [Tutorial](https://systemdesigntutorial.com/m05-sql-vs-nosql) · [AlgoMaster](https://algomaster.io/learn/system-design/sql-vs-nosql) | 2 | Wednesday |
| M.06 | Indexes and B-trees | [Tutorial](https://systemdesigntutorial.com/m06-indexes-btrees) · [AlgoMaster](https://algomaster.io/learn/system-design/b-trees) | 2 | Wednesday |
| M.07 | Caching | [Tutorial](https://systemdesigntutorial.com/m07-caching) · [AlgoMaster](https://algomaster.io/learn/system-design/caching-strategies) | 2 | Wednesday |
| M.13 | Statelessness | [Tutorial](https://systemdesigntutorial.com/m13-statelessness) · [AlgoMaster: sessions vs tokens](https://algomaster.io/learn/system-design/session-vs-token-auth) | 2 | Friday |
| M.14 | Auth: sessions, JWT, OAuth | [Tutorial](https://systemdesigntutorial.com/m14-auth) · [AlgoMaster](https://algomaster.io/learn/system-design/authentication-authorization) | 2 | Friday |
| M.10 | Load balancing | [Tutorial](https://systemdesigntutorial.com/m10-load-balancing) · [AlgoMaster](https://algomaster.io/learn/system-design/load-balancers) | 3 | Wednesday |
| M.11 | DNS | [Tutorial](https://systemdesigntutorial.com/m11-dns) · [AlgoMaster](https://algomaster.io/learn/system-design/domain-name-system-dns) | 3 | Wednesday |
| M.12 | CDNs | [Tutorial](https://systemdesigntutorial.com/m12-cdns) · [AlgoMaster](https://algomaster.io/learn/system-design/content-delivery-network-cdn) | 3 | Wednesday |
| M.17 | Build: URL shortener | [Tutorial](https://systemdesigntutorial.com/m17-build-url-shortener) | 3 | Wednesday |
| M.15 | Logging and metrics | [Tutorial](https://systemdesigntutorial.com/m15-logging-metrics) · [AlgoMaster](https://algomaster.io/learn/system-design/three-pillars-observability) | 3 | Friday |
| M.16 | Reliability, SLAs, failover | [Tutorial](https://systemdesigntutorial.com/m16-reliability) · [AlgoMaster](https://algomaster.io/learn/system-design/reliability) | 3 | Friday |
| M.18 | Build: image app | [Tutorial](https://systemdesigntutorial.com/m18-build-image-app) · [AlgoMaster: object storage](https://algomaster.io/learn/system-design/object-storage) | 4 | Friday |
| M.20 | Beginner interview toolkit | [Tutorial](https://systemdesigntutorial.com/m20-interview-toolkit) · [AlgoMaster: 30 concepts](https://algomaster.io/learn/system-design/top-30-system-design-concepts) | 4 | Friday |

Week 4 Wednesday starts the intermediate track. Beginner is done when M.18 and M.20 are done on Friday of Week 4.

### Intermediate (M.21–M.46) — required for SDE3, Weeks 4–15

| Module | Topic | Read | Week | Day |
|--------|-------|------|------|-----|
| M.21 | CAP and PACELC | [Tutorial](https://systemdesigntutorial.com/m21-cap-theorem) · [AlgoMaster](https://algomaster.io/learn/system-design/cap-theorem) | 4 | Wednesday |
| M.22 | Consistency models | [Tutorial](https://systemdesigntutorial.com/m22-consistency-models) · [AlgoMaster](https://algomaster.io/learn/system-design/consistency-models) | 4 | Wednesday |
| M.23 | Time, order, and clocks | [Tutorial](https://systemdesigntutorial.com/m23-time-order-clocks) · [AlgoMaster](https://algomaster.io/learn/system-design/logical-clocks) | 5 | Friday |
| M.24 | Consensus and Raft | [Tutorial](https://systemdesigntutorial.com/m24-consensus-raft) · [AlgoMaster](https://algomaster.io/learn/system-design/raft-algorithm) | 5 | Friday |
| M.25 | Replication patterns | [Tutorial](https://systemdesigntutorial.com/m25-replication-patterns) · [AlgoMaster](https://algomaster.io/learn/system-design/database-replication) | 5 | Friday |
| M.26 | Message brokers | [Tutorial](https://systemdesigntutorial.com/m26-message-brokers) · [AlgoMaster](https://algomaster.io/learn/system-design/message-brokers) | 6 | Friday |
| M.27 | Pub/sub, fanout, dead letters | [Tutorial](https://systemdesigntutorial.com/m27-pubsub-patterns) · [AlgoMaster: pub/sub](https://algomaster.io/learn/system-design/pub-sub) · [Dead letters](https://algomaster.io/learn/system-design/dead-letter-queues) | 6 | Friday |
| M.33 | API gateways and BFFs | [Tutorial](https://systemdesigntutorial.com/m33-api-gateways) · [AlgoMaster](https://algomaster.io/learn/system-design/api-gateways) | 7 | Friday |
| M.34 | Service mesh | [Tutorial](https://systemdesigntutorial.com/m34-service-mesh) · [AlgoMaster](https://algomaster.io/learn/system-design/service-mesh) | 7 | Friday |
| M.35 | Service discovery | [Tutorial](https://systemdesigntutorial.com/m35-service-discovery) · [AlgoMaster](https://algomaster.io/learn/system-design/service-discovery) | 7 | Friday |
| M.28 | Event sourcing | [Tutorial](https://systemdesigntutorial.com/m28-event-sourcing) · [AlgoMaster](https://algomaster.io/learn/system-design/event-sourcing) | 8 | Friday |
| M.29 | CQRS | [Tutorial](https://systemdesigntutorial.com/m29-cqrs) · [AlgoMaster](https://algomaster.io/learn/system-design/cqrs) | 8 | Friday |
| M.30 | Sagas | [Tutorial](https://systemdesigntutorial.com/m30-sagas) · [AlgoMaster](https://algomaster.io/learn/system-design/saga-pattern) | 9 | Friday |
| M.31 | Exactly-once, idempotency, outbox | [Tutorial](https://systemdesigntutorial.com/m31-exactly-once) · [Delivery](https://algomaster.io/learn/system-design/delivery-semantics) · [Idempotency](https://algomaster.io/learn/system-design/idempotency) · [Outbox](https://algomaster.io/learn/system-design/outbox-pattern) | 9 | Friday |
| M.32 | Service boundaries | [Tutorial](https://systemdesigntutorial.com/m32-service-boundaries) · [AlgoMaster](https://algomaster.io/learn/system-design/microservices-architecture) | 10 | Friday |
| M.38 | Sync vs async, orchestration vs choreography | [Tutorial](https://systemdesigntutorial.com/m38-inter-service-communication) · [AlgoMaster](https://algomaster.io/learn/system-design/event-driven-architecture) | 10 | Friday |
| M.36 | Distributed tracing | [Tutorial](https://systemdesigntutorial.com/m36-distributed-tracing) · [AlgoMaster](https://algomaster.io/learn/system-design/distributed-tracing) | 11 | Friday |
| M.37 | Polyglot persistence | [Tutorial](https://systemdesigntutorial.com/m37-polyglot-persistence) · [AlgoMaster](https://algomaster.io/learn/system-design/database-types) | 11 | Friday |
| M.39 | Batch vs stream | [Tutorial](https://systemdesigntutorial.com/m39-batch-vs-stream) · [AlgoMaster](https://algomaster.io/learn/system-design/batch-vs-stream-processing) | 12 | Friday |
| M.42 | Change data capture | [Tutorial](https://systemdesigntutorial.com/m42-cdc) · [AlgoMaster](https://algomaster.io/learn/system-design/change-data-capture-cdc) | 12 | Friday |
| M.40 | Windowing | [Tutorial](https://systemdesigntutorial.com/m40-windowing) · [AlgoMaster: streaming engines](https://algomaster.io/learn/system-design/streaming-engines) | 13 | Friday |
| M.41 | Stateful stream processing | [Tutorial](https://systemdesigntutorial.com/m41-stateful-streams) · [AlgoMaster: streaming engines](https://algomaster.io/learn/system-design/streaming-engines) | 13 | Friday |
| M.43 | Real-time analytics | [Tutorial](https://systemdesigntutorial.com/m43-realtime-analytics) · [AlgoMaster: streaming engines](https://algomaster.io/learn/system-design/streaming-engines) | 13 | Friday |
| M.44 | Build: distributed key-value store | [Tutorial](https://systemdesigntutorial.com/m44-distributed-kv) · [Xu Vol 1, Ch 6](file:///Users/piyushtakale/Developer/worksutra/techbook/System%20Design%20Interview%20by%20Alex%20Xu%20vol%201.pdf) · [Xu Vol 1, Ch 5](file:///Users/piyushtakale/Developer/worksutra/techbook/System%20Design%20Interview%20by%20Alex%20Xu%20vol%201.pdf) · [AlgoMaster: key-value stores](https://algomaster.io/learn/system-design/key-value-stores) · [AlgoMaster: consistent hashing](https://algomaster.io/learn/system-design/consistent-hashing) | 14 | Friday |
| M.46 | L4–L6 interview toolkit | [Tutorial](https://systemdesigntutorial.com/m46-interview-toolkit) · [AlgoMaster: 30 concepts](https://algomaster.io/learn/system-design/top-30-system-design-concepts) | 14 | Friday |
| M.45 | Build: real-time analytics platform | [Tutorial](https://systemdesigntutorial.com/m45-realtime-platform) · [AlgoMaster: streaming engines](https://algomaster.io/learn/system-design/streaming-engines) | 15 | Friday |

Wednesday from Week 5 onward is a full design from the problem list, using the modules you have already read. Do not open a new module cluster on Wednesday.

### Curriculum builds

These three are walked, not added as problem 21–23.

| Build | Read | When |
|-------|------|------|
| URL shortener (M.17) | [Tutorial](https://systemdesigntutorial.com/m17-build-url-shortener) · [Xu Vol 1, Ch 8](file:///Users/piyushtakale/Developer/worksutra/techbook/System%20Design%20Interview%20by%20Alex%20Xu%20vol%201.pdf) | Week 3 Wednesday. This is problem 1 |
| Image app (M.18) | [Tutorial](https://systemdesigntutorial.com/m18-build-image-app) · [Object storage](https://algomaster.io/learn/system-design/object-storage) | Week 4 Friday. File storage (problem 8) is the full design later |
| Distributed key-value store (M.44) | [Tutorial](https://systemdesigntutorial.com/m44-distributed-kv) · [Xu Vol 1, Ch 6 — key-value store](file:///Users/piyushtakale/Developer/worksutra/techbook/System%20Design%20Interview%20by%20Alex%20Xu%20vol%201.pdf) · [Xu Vol 1, Ch 5 — consistent hashing](file:///Users/piyushtakale/Developer/worksutra/techbook/System%20Design%20Interview%20by%20Alex%20Xu%20vol%201.pdf) · [AlgoMaster: key-value stores](https://algomaster.io/learn/system-design/key-value-stores) · [AlgoMaster: consistent hashing](https://algomaster.io/learn/system-design/consistent-hashing) | Week 14 Friday |
| Real-time analytics platform (M.45) | [Tutorial](https://systemdesigntutorial.com/m45-realtime-platform) | Week 15 Friday. Same shape as the ad-click problem, which stays in the bank |

### Wednesday designs

| Week | Design | Problem |
|------|--------|---------|
| 1 | Food-delivery sketch only. Not a full write-up | — |
| 2 | Where the food-delivery MVP stores data, and why | — |
| 3 | URL shortener | 1 |
| 4 | Notification system. A queue can appear in the diagram; Kafka vs RabbitMQ is Week 6 | 5 |
| 5 | News feed | 2 |
| 6 | Chat | 3 |
| 7 | Video streaming | 4 |
| 8 | File storage | 8 |
| 9 | Ride sharing | 6 |
| 10 | E-commerce | 9 |
| 11 | Food delivery at scale | 7 |
| 12 | Web crawler | 10 |
| 13 | Stock trading | 12 |
| 14 | Distributed job scheduler | 13 |
| 15 | Collaborative editor | 20 |
| 16 | Food delivery again, defended at SDE3 depth | 7 |

That is every frequent problem once, food delivery a second time under mock conditions, and three unique problems (stock trading, job scheduler, collaborative editor).

### Bank — not scheduled

Use these when a mock asks, or on a Sunday after Week 12 if the scheduled design is already solid. Do not swap one in by dropping an intermediate module.

| Problem | Why it can wait |
|---------|-----------------|
| 11. Online code compiler | Sandboxing is real, and it rarely shows up before the frequent ten |
| 14. Live streaming | Video streaming (problem 4) already covers ingest, transcode, and CDN |
| 15. CDN | M.12 in Week 3 is the concept. Week 14 is the job scheduler, not a second CDN design |
| 16. Hotel booking aggregator | Search plus booking is close to e-commerce and the LLD reservation work |
| 17. Multiplayer gaming backend | Realtime sync is practiced on chat and the collaborative editor |
| 18. Ad click aggregator | M.45 on Week 15 Friday is this shape |
| 19. Parking lot at IoT scale | Class-level parking lot is on the LLD and machine-coding days |

---

## Expert reference (M.47–M.73) — not scheduled

Staff-level depth. Do not study these inside the 16 weeks. If a mock stalls on one of them, open that row’s link after the mock, then return to the schedule.

| Module | Topic | Read |
|--------|-------|------|
| M.47 | Paxos and Multi-Paxos | [Tutorial](https://systemdesigntutorial.com/m47-consensus) · [AlgoMaster](https://algomaster.io/learn/system-design/paxos-algorithm) |
| M.48 | Byzantine fault tolerance | [Tutorial](https://systemdesigntutorial.com/m48-bft) |
| M.49 | Time and causality | [Tutorial](https://systemdesigntutorial.com/m49-time-causality) · [AlgoMaster](https://algomaster.io/learn/system-design/vector-clocks) |
| M.50 | Linearizability and vendor consistency | [Tutorial](https://systemdesigntutorial.com/m50-consistency-models) · [AlgoMaster](https://algomaster.io/learn/system-design/consistency-models) |
| M.51 | Distributed transactions | [Tutorial](https://systemdesigntutorial.com/m51-distributed-transactions) · [AlgoMaster: 2PC](https://algomaster.io/learn/system-design/two-phase-commit-protocol) |
| M.52 | Geo-distributed transactions | [Tutorial](https://systemdesigntutorial.com/m52-geo-distributed-transactions) |
| M.53 | B+ trees vs LSM trees | [Tutorial](https://systemdesigntutorial.com/m53-storage-engine-internals) · [AlgoMaster](https://algomaster.io/learn/system-design/lsm-trees) |
| M.54 | Hardware-aware design | [Tutorial](https://systemdesigntutorial.com/m54-hardware-aware-design) |
| M.55 | Formal methods and TLA+ | [Tutorial](https://systemdesigntutorial.com/m55-formal-methods) |
| M.56 | Custom protocols and QUIC | [Tutorial](https://systemdesigntutorial.com/m56-custom-protocols) |
| M.57 | Query engine internals | [Tutorial](https://systemdesigntutorial.com/m57-query-engines) · [AlgoMaster](https://algomaster.io/learn/system-design/query-optimization) |
| M.58 | Vector databases and ANN | [Tutorial](https://systemdesigntutorial.com/m58-vector-databases) · [AlgoMaster](https://algomaster.io/learn/system-design/vector-databases) |
| M.59 | Search engine internals | [Tutorial](https://systemdesigntutorial.com/m59-search-engines) · [AlgoMaster](https://algomaster.io/learn/system-design/full-text-search-engines) |
| M.60 | Time-series databases | [Tutorial](https://systemdesigntutorial.com/m60-time-series) · [AlgoMaster](https://algomaster.io/learn/system-design/time-series-databases) |
| M.61 | Streaming architectures | [Tutorial](https://systemdesigntutorial.com/m61-streaming) · [AlgoMaster](https://algomaster.io/learn/system-design/streaming-engines) |
| M.62 | Data lakehouse | [Tutorial](https://systemdesigntutorial.com/m62-lakehouse) · [AlgoMaster](https://algomaster.io/learn/system-design/data-lakehouse) |
| M.63 | Data mesh and contracts | [Tutorial](https://systemdesigntutorial.com/m63-data-mesh) |
| M.64 | Distributed ML training | [Tutorial](https://systemdesigntutorial.com/m64-distributed-ml) |
| M.65 | Inference serving | [Tutorial](https://systemdesigntutorial.com/m65-inference-serving) |
| M.66 | Observability at scale | [Tutorial](https://systemdesigntutorial.com/m66-observability) · [AlgoMaster](https://algomaster.io/learn/system-design/three-pillars-observability) |
| M.67 | Chaos engineering | [Tutorial](https://systemdesigntutorial.com/m67-chaos-engineering) · [AlgoMaster: handling failures](https://algomaster.io/learn/system-design/handling-failures-in-distributed-systems) |
| M.68 | Multi-tenant SaaS | [Tutorial](https://systemdesigntutorial.com/m68-multi-tenant-saas) |
| M.69 | Disaster recovery | [Tutorial](https://systemdesigntutorial.com/m69-disaster-recovery) |
| M.70 | Cost and FinOps | [Tutorial](https://systemdesigntutorial.com/m70-cost-finops) |
| M.71 | Platform engineering | [Tutorial](https://systemdesigntutorial.com/m71-platform-engineering) |
| M.72 | Privacy and compliance | [Tutorial](https://systemdesigntutorial.com/m72-privacy-compliance) |
| M.73 | Staff+ interview toolkit | [Tutorial](https://systemdesigntutorial.com/m73-expert-interview-toolkit) |

---

## 20 HLD Problems

Attempt the design before you open a solution. System Design Tutorial comes first, then the Alex Xu chapter when Volume 1 has that problem. AlgoMaster stays on the line when that lesson is about the same idea, so you can see whether it is free. The practice line is the calendar in `01_16Week_Schedule.md`. “Bank” means there is no dedicated day.

### FREQUENT PROBLEMS (10)

#### 1. Design URL Shortener (TinyURL)

**Read:** [Tutorial: URL shortener](https://systemdesigntutorial.com/m17-build-url-shortener) · [Xu Vol 1, Ch 8 — URL shortener](file:///Users/piyushtakale/Developer/worksutra/techbook/System%20Design%20Interview%20by%20Alex%20Xu%20vol%201.pdf) · [AlgoMaster: consistent hashing](https://algomaster.io/learn/system-design/consistent-hashing)

**Requirements:**
- Generate short URLs from long URLs
- Redirect short URLs to original
- Analytics: click count, referrer, location
- Custom short URLs (optional)

**Key Components:**
- Hashing algorithm (Base62, MD5, SHA-256)
- Key-value store (Redis for cache, DB for persistence)
- Database sharding strategy
- CDN for static content

**Scale:**
- 100M+ URLs
- <10ms redirect latency
- 99.99% availability

**Practice:** Week 3 Wednesday. This is beginner build M.17.

---

#### 2. Design News Feed / Timeline (Twitter, Facebook)

**Read:** [Tutorial: caching](https://systemdesigntutorial.com/m07-caching) · [Tutorial: pub/sub](https://systemdesigntutorial.com/m27-pubsub-patterns) · [Xu Vol 1, Ch 11 — news feed](file:///Users/piyushtakale/Developer/worksutra/techbook/System%20Design%20Interview%20by%20Alex%20Xu%20vol%201.pdf) · [AlgoMaster: caching](https://algomaster.io/learn/system-design/caching-strategies) · [AlgoMaster: pub/sub](https://algomaster.io/learn/system-design/pub-sub)

**Requirements:**
- Users post tweets/posts
- Followers see posts in timeline
- Real-time updates
- Rich media support

**Key Components:**
- Fan-out on write vs fan-out on read
- Graph database for social connections
- Feed generation service
- Caching strategy (Redis)
- Pagination (cursor-based)

**Scale:**
- 500M+ users
- 10K+ posts/second
- Timeline latency <200ms

**Practice:** Week 5 Wednesday.

---

#### 3. Design Chat/Messaging System (WhatsApp, Slack)

**Read:** [Xu Vol 1, Ch 12 — chat system](file:///Users/piyushtakale/Developer/worksutra/techbook/System%20Design%20Interview%20by%20Alex%20Xu%20vol%201.pdf) · [Tutorial: message brokers](https://systemdesigntutorial.com/m26-message-brokers) · [AlgoMaster: message brokers](https://algomaster.io/learn/system-design/message-brokers) · [AlgoMaster: WebSockets](https://algomaster.io/learn/system-design/websockets)

**Requirements:**
- 1:1 and group messaging
- Message persistence
- Read receipts, typing indicators
- Media sharing

**Key Components:**
- WebSocket connections
- Message queue (Kafka)
- Database for message history
- Presence service (online/offline)
- End-to-end encryption (optional)

**Scale:**
- 1B+ users
- 50K+ messages/second
- <100ms message delivery

**Practice:** Week 6 Wednesday. Use M.26 and M.27 from Friday of the same week if the design needs a broker.

---

#### 4. Design Video Streaming Platform (YouTube, Netflix)

**Read:** [Tutorial: CDNs](https://systemdesigntutorial.com/m12-cdns) · [Xu Vol 1, Ch 14 — YouTube](file:///Users/piyushtakale/Developer/worksutra/techbook/System%20Design%20Interview%20by%20Alex%20Xu%20vol%201.pdf) · [AlgoMaster: object storage](https://algomaster.io/learn/system-design/object-storage)

**Requirements:**
- Video upload and transcoding
- Adaptive bitrate streaming
- Recommendations
- Subscriptions, playlists

**Key Components:**
- Object storage (S3)
- CDN for video delivery
- Transcoding service (FFmpeg)
- Recommendation engine
- Metadata database

**Scale:**
- 100M+ videos
- Petabyte storage
- Millions of concurrent streams

**Practice:** Week 7 Wednesday.

---

#### 5. Design Notification System

**Read:** [Tutorial: pub/sub and dead letters](https://systemdesigntutorial.com/m27-pubsub-patterns) · [Tutorial: message brokers](https://systemdesigntutorial.com/m26-message-brokers) · [Xu Vol 1, Ch 10 — notification system](file:///Users/piyushtakale/Developer/worksutra/techbook/System%20Design%20Interview%20by%20Alex%20Xu%20vol%201.pdf) · [AlgoMaster: message queues](https://algomaster.io/learn/system-design/message-queues) · [AlgoMaster: dead letters](https://algomaster.io/learn/system-design/dead-letter-queues)

**Requirements:**
- Email, SMS, push notifications
- Templates, personalization
- Retry logic, dead-letter handling
- Rate limiting

**Key Components:**
- Event-driven architecture (Kafka)
- Template service
- Provider integration (SendGrid, Twilio, FCM)
- Priority queue for urgent notifications

**Scale:**
- Billions of notifications/day
- <5s delivery for urgent notifications
- 99.9% delivery rate

**Practice:** Week 4 Wednesday. Draw the queue; the broker deep dive is Week 6.

---

#### 6. Design Ride Sharing Service (Uber, Lyft)

**Read:** [AlgoMaster: geohash](https://algomaster.io/learn/system-design/geohash) · [AlgoMaster: WebSockets](https://algomaster.io/learn/system-design/websockets)

**Requirements:**
- Real-time location tracking
- Driver-rider matching
- ETA calculation
- Surge pricing
- Payment integration

**Key Components:**
- Geospatial indexing (GeoHash, R-tree)
- WebSocket for real-time updates
- Matching algorithm
- Pricing engine
- Trip management service

**Scale:**
- Million concurrent rides
- <1s matching latency
- <50ms location updates

**Practice:** Week 9 Wednesday.

---

#### 7. Design Food Delivery App (Swiggy, Zomato)

**Read:** [Tutorial: sagas](https://systemdesigntutorial.com/m30-sagas) · [Tutorial: idempotency](https://systemdesigntutorial.com/m31-exactly-once) · [AlgoMaster: sagas](https://algomaster.io/learn/system-design/saga-pattern) · [AlgoMaster: geohash](https://algomaster.io/learn/system-design/geohash) · [AlgoMaster: idempotency](https://algomaster.io/learn/system-design/idempotency)

**Requirements:**
- Restaurant discovery
- Order placement and tracking
- Delivery partner assignment
- Payment processing
- Ratings and reviews

**Key Components:**
- Search service (Elasticsearch)
- Order management service
- Delivery assignment algorithm
- Real-time tracking (WebSocket)
- Payment gateway integration

**Scale:**
- Million orders/day
- <2s order confirmation
- <5s delivery assignment

**Practice:** Week 11 Wednesday, then again as the Week 16 SDE3 mock.

---

#### 8. Design File Storage & Sharing (Dropbox, Google Drive)

**Read:** [Xu Vol 1, Ch 15 — Google Drive](file:///Users/piyushtakale/Developer/worksutra/techbook/System%20Design%20Interview%20by%20Alex%20Xu%20vol%201.pdf) · [Tutorial: image app, same storage and CDN shape](https://systemdesigntutorial.com/m18-build-image-app) · [AlgoMaster: object storage](https://algomaster.io/learn/system-design/object-storage)

**Requirements:**
- File upload/download
- Sync across devices
- Versioning
- Sharing and permissions

**Key Components:**
- Chunking and deduplication
- Object storage (S3)
- Metadata database
- Sync service
- CDN for downloads

**Scale:**
- Petabyte storage
- Millions of concurrent users
- <1s sync latency

**Practice:** Week 8 Wednesday. The shorter image-app walkthrough is Week 4 Friday (M.18).

---

#### 9. Design E-commerce Platform (Amazon, Flipkart)

**Read:** [Tutorial: sagas, checkout across inventory and payment](https://systemdesigntutorial.com/m30-sagas) · [AlgoMaster: sagas](https://algomaster.io/learn/system-design/saga-pattern) · [AlgoMaster: full-text search](https://algomaster.io/learn/system-design/full-text-search-engines)

**Requirements:**
- Product catalog and search
- Shopping cart
- Inventory management
- Order management
- Payment processing
- Recommendations

**Key Components:**
- Product search (Elasticsearch)
- Inventory service
- Order saga pattern
- Payment service
- Recommendation engine

**Scale:**
- Billion products
- Million orders/day
- <100ms search latency

**Practice:** Week 10 Wednesday. Lean on sagas and idempotency from Week 9.

---

#### 10. Design Web Crawler / Search Engine

**Read:** [Xu Vol 1, Ch 9 — web crawler](file:///Users/piyushtakale/Developer/worksutra/techbook/System%20Design%20Interview%20by%20Alex%20Xu%20vol%201.pdf) · [Tutorial: message brokers, the URL frontier](https://systemdesigntutorial.com/m26-message-brokers) · [Tutorial: search internals](https://systemdesigntutorial.com/m59-search-engines) · [AlgoMaster: message queues](https://algomaster.io/learn/system-design/message-queues) · [AlgoMaster: full-text search](https://algomaster.io/learn/system-design/full-text-search-engines)

**Requirements:**
- Crawl billions of web pages
- Respect robots.txt, politeness
- Deduplication
- Indexing for search

**Key Components:**
- URL frontier (priority queue)
- Distributed workers
- Content deduplication (MinHash)
- Indexing service
- Storage (HDFS, S3)

**Scale:**
- 10B+ pages
- 100K pages/second crawl rate
- <1s search latency

**Practice:** Week 12 Wednesday.

---

### UNIQUE PROBLEMS (10)

#### 11. Design Online Code Compiler (LeetCode, HackerRank)

**Read:** [Tutorial: message brokers, the execution queue](https://systemdesigntutorial.com/m26-message-brokers) · [AlgoMaster: message queues](https://algomaster.io/learn/system-design/message-queues)

**Requirements:**
- Code submission and execution
- Multiple language support
- Test case evaluation
- Result streaming

**Key Components:**
- Containerization (Docker)
- Code execution sandbox
- Queue for job processing
- Result caching

**Scale:**
- 10K+ concurrent executions
- <5s execution time
- Secure sandboxing

**Practice:** Bank. No dedicated day.

---

#### 12. Design Stock Trading Platform (Zerodha, Robinhood)

**Read:** [Tutorial: message brokers, the order path](https://systemdesigntutorial.com/m26-message-brokers) · [AlgoMaster: message queues](https://algomaster.io/learn/system-design/message-queues) · [AlgoMaster: WebSockets, the quote path](https://algomaster.io/learn/system-design/websockets)

**Requirements:**
- Real-time stock quotes
- Order placement (buy/sell)
- Order matching engine
- Portfolio management
- Risk management

**Key Components:**
- Order book (buy/sell queues)
- Matching engine (price-time priority)
- Real-time WebSocket for quotes
- Risk management service
- Settlement service

**Scale:**
- Million trades/day
- <1ms order matching
- <100ms quote updates

**Practice:** Week 13 Wednesday.

---

#### 13. Design Distributed Job Scheduler (Airflow-like)

**Read:** [Tutorial: message brokers](https://systemdesigntutorial.com/m26-message-brokers) · [Tutorial: idempotency](https://systemdesigntutorial.com/m31-exactly-once) · [AlgoMaster: message queues](https://algomaster.io/learn/system-design/message-queues) · [AlgoMaster: idempotency](https://algomaster.io/learn/system-design/idempotency)

**Requirements:**
- DAG-based job dependencies
- Cron scheduling
- Retry and failure handling
- Worker pool management

**Key Components:**
- DAG parser
- Scheduler service
- Worker pool
- Task queue (Kafka/RabbitMQ)
- State persistence

**Scale:**
- 100K+ jobs/day
- <1s scheduling latency
- 99.9% job completion rate

**Practice:** Week 14 Wednesday.

---

#### 14. Design Live Streaming Platform (Twitch, YouTube Live)

**Read:** [Tutorial: CDNs](https://systemdesigntutorial.com/m12-cdns) · [AlgoMaster: WebSockets, the live chat](https://algomaster.io/learn/system-design/websockets)

**Requirements:**
- Live video ingestion (RTMP/WebRTC)
- Low-latency streaming
- Chat integration
- Viewer analytics

**Key Components:**
- Ingestion service
- Transcoding service
- CDN edge servers
- Real-time chat (WebSocket)
- Analytics service

**Scale:**
- 10K+ concurrent streams
- <2s end-to-end latency
- Million concurrent viewers

**Practice:** Bank. Video streaming in Week 7 already covers ingest, transcode, and CDN.

---

#### 15. Design Content Delivery Network (CDN)

**Read:** [Tutorial: CDNs](https://systemdesigntutorial.com/m12-cdns) · [AlgoMaster: CDN](https://algomaster.io/learn/system-design/content-delivery-network-cdn)

**Requirements:**
- Global content distribution
- Cache invalidation
- Geographic routing
- Origin pull/push

**Key Components:**
- Edge servers
- DNS routing (GeoDNS)
- Cache management
- Origin servers
- Analytics and logging

**Scale:**
- Global reach
- TB/sec bandwidth
- <50ms cache hit latency

**Practice:** Bank. The CDN concept is M.12 on Week 3 Wednesday. Week 14’s full design is the job scheduler.

---

#### 16. Design Hotel Booking Aggregator (Booking.com, Airbnb)

**Read:** [Tutorial: sagas, the booking across hotel APIs](https://systemdesigntutorial.com/m30-sagas) · [AlgoMaster: sagas](https://algomaster.io/learn/system-design/saga-pattern) · [AlgoMaster: full-text search](https://algomaster.io/learn/system-design/full-text-search-engines)

**Requirements:**
- Aggregation from multiple sources
- Price comparison
- Availability sync
- Booking flow

**Key Components:**
- Aggregator service (APIs to hotels)
- Search and filter
- Booking service
- Payment integration
- Cancellation handling

**Scale:**
- 100K+ hotels
- Million bookings/day
- <500ms search latency

**Practice:** Bank. No dedicated day.

---

#### 17. Design Online Multiplayer Gaming Backend

**Read:** [AlgoMaster: WebSockets](https://algomaster.io/learn/system-design/websockets)

**Requirements:**
- Game state synchronization
- Matchmaking
- Leaderboard
- Anti-cheat measures

**Key Components:**
- Game server cluster
- State synchronization (WebSocket)
- Matchmaking algorithm
- Leaderboard service (Redis sorted sets)
- Analytics service

**Scale:**
- Million concurrent players
- <100ms state updates
- <1s matchmaking

**Practice:** Bank. No dedicated day.

---

#### 18. Design Ad Click Aggregator (Google Ads Analytics)

**Read:** [Tutorial: real-time analytics](https://systemdesigntutorial.com/m43-realtime-analytics) · [Tutorial: analytics platform](https://systemdesigntutorial.com/m45-realtime-platform)

**Requirements:**
- Real-time click tracking
- Aggregation by campaign, advertiser
- Fraud detection
- Reporting dashboard

**Key Components:**
- Event streaming (Kafka)
- Real-time aggregation (Flink/Spark)
- Fraud detection service
- Data warehouse
- Dashboard service

**Scale:**
- Billion clicks/day
- Real-time aggregation
- <1s dashboard updates

**Practice:** Bank. The Week 15 Friday walkthrough (M.45) is this shape. Do not also do a full Wednesday design.

---

#### 19. Design Parking Lot Management at Scale (IoT sensors)

**Read:** [Tutorial: message brokers, sensor events](https://systemdesigntutorial.com/m26-message-brokers) · [Tutorial: stateful streams, current occupancy](https://systemdesigntutorial.com/m41-stateful-streams) · [AlgoMaster: streaming engines](https://algomaster.io/learn/system-design/streaming-engines)

**Requirements:**
- Real-time occupancy tracking
- IoT sensor data ingestion
- Analytics dashboard
- Mobile app integration

**Key Components:**
- IoT gateway service
- Real-time data processing
- Occupancy database
- Analytics service
- Mobile API

**Scale:**
- 100K+ parking spots
- City-wide deployment
- <1s occupancy updates

**Practice:** Bank. Class-level parking lot is an LLD day, not this design.

---

#### 20. Design Collaborative Code Editor (Google Docs for code)

**Read:** [AlgoMaster: operational transformation](https://algomaster.io/learn/system-design/operational-transformation) · [AlgoMaster: CRDTs](https://algomaster.io/learn/system-design/crdts) · [AlgoMaster: WebSockets](https://algomaster.io/learn/system-design/websockets)

**Requirements:**
- Real-time collaborative editing
- Conflict resolution
- Version history
- Code execution (optional)

**Key Components:**
- Operational transformation (OT) or CRDT
- WebSocket connections
- Document storage
- Version control
- Code execution sandbox

**Scale:**
- 1K+ concurrent users/doc
- <100ms sync latency
- Conflict-free merges

**Practice:** Week 15 Wednesday.

---

## HLD Practice Methodology

### Problem-Solving Framework (45-60 minutes)

1. **Requirements (5 min)**
   - Functional requirements
   - Non-functional requirements (scale, latency, availability)

2. **Back-of-envelope estimation (5 min)**
   - Traffic, storage, bandwidth
   - Number of servers needed

3. **High-level architecture (15 min)**
   - Draw components and data flow
   - Identify bottlenecks

4. **Deep dive (20 min)**
   - Database schema
   - API design
   - Scaling strategy

5. **Wrap-up (5 min)**
   - Trade-offs
   - Future improvements

### How a session is spent

On a design Wednesday, use the framework above for 45–60 minutes, then spend the rest of the session on the trade-off you understand least. On a Friday module block, read the modules and write five lines: the decision, the alternative, and when the alternative wins. Do not redraw a full system on Friday unless that Friday is M.18, M.44, or M.45.

### Resources

- [System Design Tutorial](https://systemdesigntutorial.com/) — primary reading, module by module
- [AlgoMaster System Design](https://algomaster.io/learn/system-design/course-roadmap) — second explanation, linked per topic above
- [System Design Interview, Alex Xu, Vol 1](file:///Users/piyushtakale/Developer/worksutra/techbook/System%20Design%20Interview%20by%20Alex%20Xu%20vol%201.pdf) — the chapter named on the problem, after you attempt it
- Gaurav Sen, ByteByteGo — short refresh before a mock

### Success metrics

- **Week 4:** Beginner modules M.01–M.20 done. URL shortener and notification system designed. Image-app walkthrough done.
- **Week 8:** Can design news feed, chat, video, and file storage, and can explain replication, brokers, event sourcing, and CQRS without notes.
- **Week 12:** All 10 frequent problems designed once. Sagas, idempotency, tracing, and CDC are familiar.
- **Week 15:** Intermediate modules M.21–M.46 done, including the key-value and analytics walkthroughs.
- **Week 16:** Food delivery defended at SDE3 depth. Expert modules M.47–M.73 still unread, on purpose. The seven bank problems are optional.
