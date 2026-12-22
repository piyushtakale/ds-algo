# 16-Week Detailed Schedule

## Weekly Rhythm

| Day | Main Focus | Time | Secondary Activity |
|-----|-----------|------|-------------------|
| Monday | DSA Practice | 3-4 hrs | — |
| Tuesday | Swiggy Project | 3-4 hrs | — |
| Wednesday | HLD / System Design | 3-4 hrs | Job applications (30 min after Week 4) |
| Thursday | LLD or Machine Coding | 3-4 hrs | — |
| Friday | HLD reading, then AI / job work | 2.5-3 hrs | Design block 60–75 min, then the agentic task. Job applications (30 min after Week 4) |
| Saturday | Deep Work: Project or Hard DSA | 4-6 hrs | Job applications (30 min after Week 4) |
| Sunday | Review, Behavioral, Weekly Planning | 3-4 hrs | Job applications (30 min after Week 4) |

**Job-search rule after Week 4:** Check alerts every day (5-10 min), apply/tailor/profile work on alternate dates for ~30 min. Never wait for a weekly "job-search day."

**Friday rule:** The first 60–75 minutes are the HLD module cluster from [`03_HLD_Track.md`](https://github.com/piyushtakale/fitness/blob/main/build-what-matters/skill-growth/sde2-sde3-job-prep/03_HLD_Track.md) in the fitness repo. The rest is the AI task in `08_AI_Agentic_Dev_Track.md`. If the day runs long, shorten the AI task. Do not drop the design block. LLD stays on Thursday.

**Design scope:** Beginner modules M.01–M.20 and intermediate modules M.21–M.46 are the whole HLD curriculum for these 16 weeks. Expert modules M.47–M.73 stay unread unless a mock exposes that gap. Machine-coding Thursdays are unchanged.

---

# Phase 1: Foundation (Weeks 1-4)

## Week 1: Setup and Arrays

**Weekly goal:** Establish your environment, start Array DSA, define the Swiggy/Zepto MVP, and learn HLD/LLD basics.

| Day | Focus | Detailed Tasks | Deliverable |
|-----|-------|----------------|-------------|
| Mon | DSA | Solve: Move Zeroes, Majority Element, Remove Duplicates from Sorted Array, Best Time to Buy/Sell Stock. For each: brute force → optimal Java solution → explain complexity aloud. | 4 solved problems + notes |
| Tue | Project | Define MVP: customer, restaurant owner, delivery partner, admin. Write user journeys. Draw service boundaries: Gateway, Auth, Restaurant, Order, Payment, Delivery, Notification. Initialize mono-repo. | `docs/mvp.md`, architecture v1 |
| Wed | HLD | Read M.01–M.04 in System Design Tutorial (AlgoMaster if you want a second pass): what a system is, client–server, HTTP/HTTPS, REST. Draw a basic food-delivery architecture from those four modules. Leave API gateways for Week 7. | 1 architecture diagram + module notes |
| Thu | LLD | From the LLD track: encapsulation, abstraction, polymorphism, inheritance vs composition, and association / aggregation / composition / dependency. All five SOLID principles. Design `User`, `Address`, `Restaurant`, `MenuItem` and name each relationship. Do not start a full problem. | Class diagram + Java skeleton |
| Fri | HLD + AI | Design block (60–75 min): M.08 latency vs throughput, M.09 vertical vs horizontal scaling, M.19 reading an architecture diagram. Then set up Cursor at home. Learn composer/agent mode, context rules, terminal use, and review workflow. Ask Cursor to scaffold a Spring Boot project; review every generated file manually. | Module notes + Cursor installed |
| Sat | Project Deep Work | Set up Spring Boot 3, Java 21/17, PostgreSQL, Flyway, Docker Compose, shared common module. Create README and local environment instructions. | Backend boots locally |
| Sun | Review | Re-solve 2 array problems without notes. Draft STAR story #1: difficult project/problem you owned. Create an error log template. | STAR #1 + review notes |

## Week 2: Strings, Bit Manipulation, and Authentication

| Day | Focus | Detailed Tasks | Deliverable |
|-----|-------|----------------|-------------|
| Mon | DSA | Solve: Valid Palindrome, Is Subsequence, Longest Common Prefix, Reverse Words in a String, Zigzag Conversion. | 5 problems |
| Tue | Project | Auth service: `User`, `Address`, roles; Flyway migrations; registration, login, password hashing, JWT access/refresh tokens. | Auth APIs working |
| Wed | HLD | Read M.05–M.07: SQL vs NoSQL, indexes and B-trees, caching (cache-aside, write-through, TTL, invalidation). Decide where the food-delivery MVP stores users, menus, and orders, and what you would cache. Replication is Week 5; do not go deep today. | DB decision document |
| Thu | Machine Coding | Implement **LRU Cache** in Java in 45 minutes: HashMap + doubly linked list; add JUnit tests. | Runnable Git repo/module |
| Fri | HLD + AI | Design block (60–75 min): M.13 statelessness and M.14 sessions vs JWT vs OAuth. Tie it to the Auth service you built on Tuesday. Then compare Copilot and Cursor. Use Cursor to generate tests for Auth; inspect, correct, and improve them. Prompt pattern: context → constraints → task → acceptance tests. | Module notes + prompt library v1 |
| Sat | Project Deep Work | API Gateway (Spring Cloud Gateway): routes, JWT validation filter, global error format, OpenAPI setup. Deploy local stack using Docker Compose. | Gateway routing Auth |
| Sun | Review | Solve: Single Number, Number of 1 Bits, Counting Bits, Reverse Bits. Draft STAR story #2: technical decision/trade-off. | 4 bit problems + STAR #2 |

## Week 3: Hashing, Restaurant Service, and LLD

| Day | Focus | Detailed Tasks | Deliverable |
|-----|-------|----------------|-------------|
| Mon | DSA | Solve: Group Anagrams, Contains Duplicate II, Isomorphic Strings, Ransom Note, Longest Consecutive Sequence. | 5 problems |
| Tue | Project | Restaurant service: schema for Restaurant, MenuCategory, MenuItem, OperatingHours; APIs for list, detail, create, menu management. | Restaurant APIs |
| Wed | HLD | Read M.10–M.12: load balancing, DNS, CDNs. Caching was Week 2; use it, do not re-read it. Design **URL Shortener** (problem 1, module M.17) for 45–60 minutes. | HLD write-up #1 |
| Thu | LLD | Read Singleton, Factory Method, and Strategy on Refactoring.Guru. Then design **Parking Lot**: requirements, entities, class diagram, spot allocation strategy, payment abstraction. Implement key classes. | Parking Lot design |
| Fri | HLD + AI | Design block (60–75 min): M.15 logging and metrics, M.16 SLAs/SLOs, redundancy, failover. Then build a small "Code Review Assistant" CLI: paste diff → LLM returns review checklist/findings. Use an API or mock initially; focus on prompt/versioning/logging. Ask it to flag missing metrics. | Module notes + mini AI tool #1 |
| Sat | Project Deep Work | Add Redis cache for popular restaurant queries. Add React + TypeScript/Vite: routing, API client, login, restaurant listing/detail pages. | Restaurant UI + caching |
| Sun | Review | Re-solve one hashing and one string problem. Record a 5-minute explanation of the project’s current architecture. | Video/self-review notes |

## Week 4: Two Pointers, Orders, and Payment Flow

| Day | Focus | Detailed Tasks | Deliverable |
|-----|-------|----------------|-------------|
| Mon | DSA | Solve: Two Sum II, Container With Most Water, 3Sum, Merge Sorted Array, Trapping Rain Water. | 5 problems |
| Tue | Project | Order service: Cart, CartItem, Order, OrderItem, order-state model. Implement cart APIs and order creation API. | Cart + order APIs |
| Wed | HLD | Read M.21 and M.22: CAP, PACELC, and consistency models. Design the **Notification System** (problem 5). A queue may appear in the diagram. Kafka vs RabbitMQ is Week 6. Idempotency is Week 9. Food delivery at scale is Week 11. | HLD write-up #2 |
| Thu | Machine Coding | Implement **Tic-Tac-Toe** in 45 minutes. Separate board, player, game, and win strategy. Add tests. The LLD track has the class notes; this day is code. | Runnable solution |
| Fri | HLD + AI | Design block (60–75 min): M.18 image-app walkthrough (storage, CDN, processing) and M.20 beginner interview toolkit. Beginner modules are done after this. Then learn RAG fundamentals: embeddings, chunking, vector store, retrieval, context-window limitations, evaluation. Build a small local document Q&A proof-of-concept. | Beginner checklist + mini AI tool #2 |
| Sat | Project Deep Work | Configure Kafka/RabbitMQ locally. Publish `OrderCreated`; implement consumer skeletons. Add React Cart and Checkout UI. | Event-driven order flow |
| Sun | Review | Month-1 review: re-solve 3 weak DSA problems, review the URL shortener and notification designs, confirm M.01–M.20 are done. Refine STAR stories. Define resume content inventory: achievements, metrics, projects. | Month-1 assessment |

---

# Phase 2: Depth and Deployment (Weeks 5-8)

## Week 5: Linked Lists, Payment, and Public Profile

| Day | Focus | Detailed Tasks | Deliverable |
|-----|-------|----------------|-------------|
| Mon | DSA | Solve: Reverse Linked List, Palindrome Linked List, Remove Nth Node From End, Copy List with Random Pointer, Add Two Numbers. | 5 problems |
| Tue | Project | Payment service: payment intent/create API, mock provider first, webhook verification, idempotency key, `PaymentSucceeded`/`PaymentFailed` events. | Payment flow |
| Wed | HLD | Design **News Feed / Timeline** (problem 2). Cover fan-out on write vs read, the celebrity problem, caching, ranking, pagination. | HLD write-up #3 + job applications |
| Thu | LLD | Read Strategy and Observer on Refactoring.Guru. Then design **Splitwise**: users/groups/expenses, equal/exact/percentage splits, balance calculation, debt simplification. | Splitwise design |
| Fri | HLD + AI + Job | Design block (60–75 min): M.23 clocks, M.24 Raft at conceptual level, M.25 single-leader vs multi-leader vs leaderless replication. Then create the one-page resume. Update LinkedIn headline/about/experience, turn on job alerts. Apply to relevant openings from the last 48 hours. | Module notes + resume v1 |
| Sat | Project Deep Work | Integrate payment service with Order service through events. Implement checkout/payment UI and order confirmation. | End-to-end order/payment |
| Sun | Review + Job | Write STAR story #3 (conflict/influence) and #4 (failure/learning). Apply/tailor for fresh jobs for 30 min. | 4 STAR stories |

## Week 6: Trees, Delivery, and AWS Basics

| Day | Focus | Detailed Tasks | Deliverable |
|-----|-------|----------------|-------------|
| Mon | DSA | Solve: Binary Tree Level Order Traversal, Validate BST, Kth Smallest in BST, Path Sum III, Serialize/Deserialize Binary Tree. | 5 problems |
| Tue | Project | Delivery service: DeliveryPartner, delivery assignment/status APIs. Implement simple allocation: available partner + lowest active orders; document limitation. | Delivery APIs |
| Wed | HLD | Design **Chat System / WhatsApp** (problem 3). Cover WebSockets, online presence, message persistence, groups, ordering, delivery and read receipts. Apply to fresh jobs. | HLD write-up #4 |
| Thu | Machine Coding | Implement **Snake and Ladder** in 60 minutes with board configuration, dice abstraction, multiple players, win condition. | Runnable solution |
| Fri | HLD + AI + Job | Design block (60–75 min): M.26 Kafka vs RabbitMQ and M.27 pub/sub, fanout, work queues, dead letters. Then learn LangChain/LangGraph: chains, tools, agents, state, memory, guardrails. Build a tool-calling agent that reads local project docs and answers architecture questions, including why the project uses its broker. | Module notes + mini AI tool #3 |
| Sat | Project Deep Work | Dockerize all services. Use Docker Compose for Gateway, services, PostgreSQL, Redis, Kafka. Add health checks. | Full local stack |
| Sun | Review + Job | Review tree templates. Practice 10-minute project architecture pitch. Apply to jobs posted within 48 hours. | Pitch recording |

## Week 7: Binary Search, AWS Deployment, and Observability

| Day | Focus | Detailed Tasks | Deliverable |
|-----|-------|----------------|-------------|
| Mon | DSA | Solve: Search in Rotated Sorted Array, Find Minimum in Rotated Array, Koko Eating Bananas, Find Peak Element, Median of Two Sorted Arrays. | 5 problems |
| Tue | Project | AWS foundation: IAM least privilege, VPC basics, security groups, RDS PostgreSQL. Migrate one service to RDS. | RDS connected |
| Wed | HLD | Design **Video Streaming** (problem 4). Cover upload, transcoding, object storage, CDN, adaptive bitrate, metadata, and recommendations. Apply to fresh jobs. | HLD write-up #5 |
| Thu | LLD | Read State and Strategy on Refactoring.Guru. Then design **Elevator System**: states, requests, scheduler, multiple elevators, concurrent events. | Elevator class design |
| Fri | HLD + AI + Job | Design block (60–75 min): M.33 API gateways and BFFs, M.35 service discovery, M.34 service mesh. Write down why you would not propose a mesh in an SDE3 interview by default. Then learn LLM application architecture: UI → backend → orchestration → retrieval/tools → model → observability. Explore LangSmith/OpenTelemetry concepts. Improve the GitHub profile README. | Module notes + AI architecture notes |
| Sat | Project Deep Work | Deploy services on AWS ECS/Fargate or a deliberately simpler EC2/Docker setup. Use ECR images, ALB routing, CloudWatch logs. Document deploy architecture. | First cloud deployment |
| Sun | Review + Job | Review binary-search invariants. Apply/tailor to fresh jobs. Audit application tracker and follow up on earlier applications. | Application tracker updated |

## Week 8: Graphs, Notifications, Mobile Readiness

| Day | Focus | Detailed Tasks | Deliverable |
|-----|-------|----------------|-------------|
| Mon | DSA | Solve: Number of Islands, Clone Graph, Rotting Oranges, Course Schedule, Word Ladder. | 5 problems |
| Tue | Project | Notification service: templates, event consumption, email provider mock/SES, retry policy, dead-letter handling design. | Notification flow |
| Wed | HLD | Design **File Storage / Dropbox** (problem 8). Cover chunking, sync, versioning, conflict handling, metadata vs blob storage. The image-app walkthrough from Week 4 is the shorter cousin. Apply to fresh jobs. | HLD write-up #6 |
| Thu | Machine Coding | Implement **Meeting Room Scheduler** in 60 minutes: rooms, time intervals, conflict detection, booking/cancellation, recurring extension discussion. The LLD conference-room notes match this problem. | Runnable solution |
| Fri | HLD + AI + Job | Design block (60–75 min): M.28 event sourcing and M.29 CQRS, including the consistency lag between the write model and the read model. Then build a RAG assistant over your project docs: ingest README and design docs, retrieve citations, answer architecture questions. Add evaluation questions. Apply to jobs. | Module notes + mini AI tool #4 |
| Sat | Project Deep Work | Deploy React frontend to S3 + CloudFront. Add Capacitor; make UI responsive; build/test Android app shell. | Public frontend + APK shell |
| Sun | Review + Job | Month-2 review: DSA weak-pattern list, the six HLD write-ups so far, and whether M.21–M.29 plus M.33–M.35 are actually understood. Project demo rehearsal. Apply and follow up. | Midpoint scorecard |

---

# Phase 3: Interview Readiness (Weeks 9-12)

## Week 9: Dynamic Programming and Real-Time Features

| Day | Focus | Detailed Tasks | Deliverable |
|-----|-------|----------------|-------------|
| Mon | DSA | Solve: Climbing Stairs, House Robber, House Robber II, Coin Change, Partition Equal Subset Sum. | 5 problems |
| Tue | Project | Add WebSocket/SSE-based order status updates. Add delivery-partner status update flow. | Live order tracking |
| Wed | HLD | Design **Ride Sharing** (problem 6). Cover geospatial indexing, location updates, matching, ETA, surge pricing, reliability. Apply to fresh jobs. | HLD write-up #7 |
| Thu | LLD | Read Strategy on Refactoring.Guru. Design **Rate Limiter**: one interface, token bucket and sliding window as strategies, in-memory vs distributed as a boundary you can name. | Rate limiter design |
| Fri | HLD + AI + Job | Design block (60–75 min): M.30 sagas (compensation, not 2PC) and M.31 at-least-once plus idempotency plus the outbox. Connect both to the order and payment flow. Then learn AI evaluation: golden dataset, groundedness, relevance, hallucination checks, latency and cost. Add a basic evaluation set to the project-doc assistant. Apply and follow up. | Module notes + evaluation report |
| Sat | Deep Work | First full coding mock (60 min) + 30 min debrief. Then fix one major project issue from your backlog. | Mock #1 scorecard |
| Sun | Review + Job | Prepare STAR #5 (leadership) and #6 (ambiguity). Apply to fresh positions. | 6 STAR stories |

## Week 10: Backtracking, Search, and Reliability

| Day | Focus | Detailed Tasks | Deliverable |
|-----|-------|----------------|-------------|
| Mon | DSA | Solve: Generate Parentheses, Permutations, Subsets, Combination Sum, N-Queens. | 5 problems |
| Tue | Project | Add Resilience4j circuit breaker, retries with exponential backoff, timeout policy, idempotent consumers. Create failure scenarios. | Resilience demo |
| Wed | HLD | Design **E-commerce** (problem 9). Cover catalog, search, cart, inventory, checkout, payments, and the order workflow. Use the saga and outbox from Week 9. Apply to fresh jobs. | HLD write-up #8 |
| Thu | Machine Coding | Implement **In-Memory Key-Value Store**: set/get/delete, TTL, expiration cleanup, thread-safety discussion. | Runnable solution |
| Fri | HLD + AI + Job | Design block (60–75 min): M.32 bounded contexts and M.38 sync vs async, orchestration vs choreography. Then build a "Project Task Assistant" that reads your GitHub issues and docs and returns a prioritized work plan. Allowed tools and guardrails stay explicit. Apply and tailor. | Module notes + mini AI tool #5 |
| Sat | Deep Work | System-design mock: Food Delivery App / Swiggy. Use your own project as evidence; record 60-minute session and critique it. | Mock #2 scorecard |
| Sun | Review + Job | Review backtracking templates and API failure scenarios. Follow up on applications/referral requests. | Follow-up log |

## Week 11: Heaps, Intervals, and Scale

| Day | Focus | Detailed Tasks | Deliverable |
|-----|-------|----------------|-------------|
| Mon | DSA | Solve: Top K Frequent Elements, K Closest Points, Merge Intervals, Insert Interval, Meeting Rooms II. | 5 problems |
| Tue | Project | Add observability: structured logs, correlation IDs, metrics, tracing (OpenTelemetry/Zipkin optional), dashboards and alarms. | Observability dashboard |
| Wed | HLD | Design **Food Delivery at Scale** (problem 7). Cover restaurant discovery, the order saga, assignment, the event bus, geo, monitoring, and payments. This is the design you will defend again in Week 16. Apply to fresh jobs. | HLD write-up #9 |
| Thu | LLD | Read State on Refactoring.Guru. Design **Movie Ticket Booking**: seat holds, booking lifecycle, how two users cannot take the same seat, pricing strategy, payment abstraction. | Booking design |
| Fri | HLD + AI + Job | Design block (60–75 min): M.36 distributed tracing and M.37 polyglot persistence (which access pattern gets which store). Then learn AI security: prompt injection, data leakage, PII, cost caps, fallback models, rate limits. Add redaction notes to the mini projects. Apply. | Module notes + AI security checklist |
| Sat | Deep Work | Full machine coding mock: **Parking Lot** or **Splitwise**, 90 minutes in Java with tests. 30 min code review. | Mock #3 code repo |
| Sun | Review + Job | Refine resume using project progress and measurable achievements. Apply/follow up. | Resume v2 |

## Week 12: Greedy, DP, and Interview Loops

| Day | Focus | Detailed Tasks | Deliverable |
|-----|-------|----------------|-------------|
| Mon | DSA | Solve: Jump Game II, Gas Station, Task Scheduler, Longest Common Subsequence, Edit Distance. | 5 problems |
| Tue | Project | Add admin dashboard essentials: restaurant management, order visibility, health summary. Add RBAC. | Admin MVP |
| Wed | HLD | Design **Web Crawler / Search** (problem 10). Cover the URL frontier, politeness, deduplication, distributed workers, and indexing. Apply to fresh jobs. This completes the 10 frequent problems. | HLD write-up #10 |
| Thu | Machine Coding | Implement **Logger Framework**: levels, appenders (console/file), configuration, thread-safe behavior. Strategy for appenders. The LLD logging notes match this problem; Chain of Responsibility is optional. | Runnable solution |
| Fri | HLD + AI + Job | Design block (60–75 min): M.39 batch vs stream (lambda vs kappa) and M.42 change data capture from the WAL or binlog. Then run an agentic coding workflow on a small project feature: plan, issue-to-PR, tests, review. Write down what the agent did and what you verified. Apply. | Module notes + agent workflow case study |
| Sat | Deep Work | Mock loop: one DSA round + one behavioral round. Review recordings/notes. | Mock #4 scorecard |
| Sun | Review + Job | Phase-3 review: top 3 DSA gaps, top 3 design gaps, top 3 project gaps. Check that the 10 frequent HLD problems each have a write-up. Streaming modules M.40, M.41, M.43–M.46 are still ahead, in Weeks 13–15. Apply and follow up. | Gap-remediation list |

---

# Phase 4: Conversion and Polish (Weeks 13-16)

## Week 13: Hard Problems and Project Documentation

| Day | Focus | Detailed Tasks | Deliverable |
|-----|-------|----------------|-------------|
| Mon | DSA | Timed hard set: Trapping Rain Water, Serialize/Deserialize Binary Tree, Word Ladder, Minimum Window Substring. Review all failures. | 4 hard problems |
| Tue | Project | Write complete architecture documentation: requirements, service ownership, APIs, schema, sequence diagrams, event flow, deployment, scaling trade-offs. | `docs/architecture.md` |
| Wed | HLD | Design **Stock Trading Platform** (problem 12). Focus on the order book, price-time priority, and latency. The code compiler stays in the bank. Apply. | HLD write-up #11 |
| Thu | LLD | Read State on Refactoring.Guru. Design the **Vending Machine**: inventory, coin validation, change, state transitions. Swap in the traffic signal only if the vending machine is already a clean design you can redraw. | LLD design |
| Fri | HLD + AI + Job | Design block (60–75 min): M.40 windowing, M.41 stateful stream processing, M.43 real-time analytics. Keep this conceptual. Then build a scoped AI feature for the Swiggy project: menu Q&A or a meal recommendation, using RAG or tool calling. Document the limitations. Apply. | Module notes + AI feature MVP |
| Sat | Deep Work | Coding mock + HLD mock on same day; simulate an interview loop. | Mock #5 scorecard |
| Sun | Review + Job | Practice 10-minute project pitch and 2-minute resume walk-through. Applications and follow-ups. | Recorded pitch |

## Week 14: Company-Agnostic Interview Mastery

| Day | Focus | Detailed Tasks | Deliverable |
|-----|-------|----------------|-------------|
| Mon | DSA | Timed mixed set from weakest patterns. Do 3 medium + 1 hard in 2 hours; spend 1 hour on review. | Weakness report |
| Tue | Project | Performance/load test using k6/JMeter. Define metrics, run baseline, identify one bottleneck, optimize and re-run. | Load-test report |
| Wed | HLD | Design **Distributed Job Scheduler** (problem 13). Cover partitions, retries, idempotent tasks, monitoring, and failure recovery. The CDN stays in the bank; M.12 already covered the concept. Apply. | HLD write-up #12 |
| Thu | Machine Coding | Implement **Shopping Cart / Inventory Reservation** in 60-90 minutes. Include clear APIs, validation, test cases. | Runnable solution |
| Fri | HLD + AI + Job | Design block (60–75 min): M.44 distributed key-value store walkthrough (consistent hashing, replication, anti-entropy) and M.46 L4–L6 interview signals, including one capacity estimate. Then learn model and tool selection: hosted API vs local model, structured outputs, function calling, embeddings, vector DB trade-offs. Update portfolio and LinkedIn with what the AI projects taught you. Apply. | Module notes + AI decision matrix |
| Sat | Deep Work | Full mock loop: DSA, LLD/machine coding, behavioral. Get peer/AI feedback. | Mock #6 scorecard |
| Sun | Review + Job | Revisit weak mock areas; application follow-up and recruiter outreach. | Improvement plan |

## Week 15: Application Acceleration and Interview Simulation

| Day | Focus | Detailed Tasks | Deliverable |
|-----|-------|----------------|-------------|
| Mon | DSA | LeetCode-style mock contest: 4 problems in 90 minutes; complete post-contest editorial analysis. | Contest review |
| Tue | Project | Production polish: error states, loading states, validation, security scan, dependency cleanup, responsive/mobile QA. | Release candidate |
| Wed | HLD | Design **Collaborative Editor** (problem 20). Explain OT or CRDT, WebSockets, and how you partition documents. Live streaming stays in the bank. Apply. | HLD write-up #13 |
| Thu | LLD | Read Observer on Refactoring.Guru. Design **Restaurant Reservation with Waitlist**: time overlap, status transitions, cancellation, and who gets notified when a table frees. Swap in airline seat selection only if this design is already clean. | LLD design |
| Fri | HLD + AI + Job | Design block (60–75 min): M.45 real-time analytics platform walkthrough. This closes the intermediate curriculum. Do not open expert modules M.47–M.73. Then build a personal job-search assistant over structured job data: tailored bullets and outreach drafts. Verify every claim yourself. Apply to fresh openings. | Intermediate checklist + mini AI tool #6 |
| Sat | Deep Work | Mock loop #7 (SDE2-focused) and mock loop #8 (SDE3-focused): compare depth, ownership, and communication. | Two scorecards |
| Sun | Review + Job | Finalize tailored resume variants: backend, full-stack, platform/microservices. Follow up/referral outreach. | Resume variants |

## Week 16: Final Readiness and Interview Pipeline

| Day | Focus | Detailed Tasks | Deliverable |
|-----|-------|----------------|-------------|
| Mon | DSA | Final DSA revision: templates for arrays, trees, graphs, DP, binary search, intervals, heaps. Solve 3 random medium/hard problems. | One-page DSA template sheet |
| Tue | Project | Final demo: verify live URL, repository setup, README, architecture diagrams, demo data, API docs, mobile build. Record 8-10 minute demo. | Portfolio-ready project |
| Wed | HLD | Final HLD mock: design the food delivery system again and defend trade-offs at SDE3 depth (saga, assignment, geo, payments, what you would not build yet). No new modules. Apply to fresh roles. | Mock #9 scorecard |
| Thu | Machine Coding | Final machine coding mock: choose an unknown problem from the machine-coding list, 90 minutes, Java + tests + a clean README. | Mock #10 repo |
| Fri | HLD + AI + Job | No new HLD module. If you want 20 minutes, restate the food-delivery trade-offs out loud. Expert modules stay closed. Then finish the AI portfolio and publish a short post on what you built and what you verified yourself. Apply and follow up. | Portfolio + post |
| Sat | Deep Work | Full interview simulation: DSA + HLD + behavioral + project deep dive. Debrief and make final notes. | Final readiness report |
| Sun | Review + Job | Retrospective. Build next 4-week maintenance plan: 3 DSA sessions, 1 design mock, 1 project/AI improvement, continuous applications. | Maintenance plan |

---

## Important Adjustments

- If you miss a weekday, **do not cram two full days together**. Move the task to Saturday/Sunday or skip the lowest-value task.
- On design days, the Wednesday design or the Friday module block is the priority. Shorten the AI task before you skip a module.
- Expert HLD modules (M.47–M.73) are not part of these 16 weeks. A mock that exposes one of them is the only reason to open it, and it does not replace the next scheduled module.
- Job applications are **time-sensitive**: check alerts daily and apply to a strong opening within 24-48 hours.
- Every completed HLD/LLD/machine-coding task should leave an artifact: diagram, markdown write-up, Java repo, tests, or recording.
