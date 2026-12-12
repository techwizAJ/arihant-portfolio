# ARIHANT KUMAR JAIN
**Email:** arihantjainn04@gmail.com | **Phone:** +91 7010459332  
**LinkedIn:** [linkedin.com/in/arihant-jain-ai](https://linkedin.com/in/arihant-jain-ai) | **GitHub:** [github.com/techwizAJ](https://github.com/techwizAJ) | **Portfolio:** [arihantjain.dev](https://arihantjain.dev)  

---

### **CORE SKILLS**
* **Languages:** Java (Core, Concurrency, Multithreading), Python, C++, Node.js, SQL
* **Backend Frameworks:** Spring Boot, Spring Cloud (Microservices), Spring Security, Spring WebFlux (Reactive Stack)
* **Distributed Systems & Storage:** Apache Kafka, Redis (Cache-Aside, Distributed Locks), MongoDB, MySQL, Elasticsearch, Azure Service Bus
* **Systems Architecture:** Distributed Transactions (Saga Orchestration, ACID), Consistency Models (Eventual/Strong Consistency), High Availability, Scalability, Low Latency Systems, Idempotency, Fault Isolation (Resilience4j Circuit Breakers, Bulkheads, Rate Limiters), Observability (OpenTelemetry, Prometheus, ELK Stack, Zipkin, JProfiler)
* **AI Systems:** Multi-Agent Systems, LangGraph (Orchestration & State Management), Retrieval-Augmented Generation (RAG) Pipelines, Knowledge Graphs, Semantic Vector Search, Claude / OpenAI LLM Integration
* **Cloud & DevOps:** AWS, Azure, Docker, Kubernetes, Terraform, Jenkins, CI/CD, Liquibase Schema Migration

---

### **PROFESSIONAL EXPERIENCE**

#### **WISSEN TECHNOLOGY | Client: MORGAN STANLEY** | Bengaluru, India
*Senior Software Engineer* | *June 2025 – Present*
* Built the Agentic Flow Accelerator, a multi-agent platform that automates market onboarding (legal entities, depositories, agent accounts). Its event-driven generators write the Liquibase schema migrations and pull requests for each new market, which took onboarding from 3 weeks to about 10 minutes with zero schema drift.
* Fixed the scalability of an insert-heavy exception-management service that hit 100% CPU and crashed at about 1,000 calls. Replaced the clustered-index write path with a lightweight view, tuned Azure Service Bus session consumers to end session timeouts, and batched inserts into one transaction. It now takes 300,000 calls in under 5 minutes.
* Created a diagnostics system for cross-border trade breaks. A distributed engine indexes database and legacy mainframe ledger streams, and a multi-agent framework with a RAG pipeline and a knowledge graph finds each break and its root cause. Investigations that took the desk weeks now take under 5 minutes.
* Led the migration of Morgan Stanley's legacy trade-scoping rules to a market-driven rules engine. The rule base is 85% less complex, which made scoping more reliable and lowered settlement risk.
* Owned the settlements adapter and Azure Bridge in the global trade settlement platform (CREST, DTC and other markets, 1.5M+ transactions a day) and worked on the settlements core and Trade Capture Interface. Delivered trapped internalisation and prime brokerage segregation (the regulatory move of client assets into segregated accounts in DTC markets). Added saga coordination and idempotent ingestion filters.

#### **TATA CONSULTANCY SERVICES (TCS) | Client: ERICSSON** | Chennai, India
*Systems Engineer* | *April 2022 – June 2025*
* Moved a core telecom provisioning microservice off synchronous HTTP polling onto an event-driven design with Apache Kafka and a Redis cache-aside layer. p99 latency fell from 12 seconds to 40 ms, with eventual consistency kept between MongoDB and the relational stores.
* Designed the Kafka event schema and partitioning (custom partitioners, consumer-group scaling, backpressure handling). It carried telemetry bursts of 100k+ RPS without losing a message.
* Rewrote blocking legacy APIs as reactive streams with Spring WebFlux and CompletableFuture, so the service handled 5x more concurrent connections at peak load.
* Added Resilience4j circuit breakers, bulkheads and rate limiters so one failing downstream provisioning system could not cascade into the rest. Secured the APIs with Spring Security and OIDC/OAuth 2.0 against Azure Active Directory.

#### **HIGHRADIUS TECHNOLOGIES** | Hyderabad, India
*Technical Consultant* | *January 2019 – March 2022*
* Built a configurable rule engine that parses and matches incoming accounts-receivable data. Straight-through payment reconciliation rose from 20% to 80% for enterprise clients, and manual AR aging cycles dropped 70%.
* Wrote the bank-statement ingestion pipeline: streaming parsers for BAI2 and MT940 that handled 500MB+ files, with transactional isolation and duplicate detection.
* Mentored 10+ junior engineers and set the team's code quality metrics, JUnit/Mockito test suites in CI/CD, and system design guidelines.

---

### **KEY PROJECTS**

#### **BoardroomIQ | Solo project**
* AI coach for consulting case interviews: 100 cases, 40 lessons, and a Boardroom Arena where four AI personas (CFO, Bear, Bull, Activist) push back on the user's thesis round by round.
* The Arena is a LangGraph state graph: a retrieval step, then the CFO, Bear, Bull and Activist in turn, each streamed from the Claude API and each reading the replies before it. Retrieval (RAG) is BM25 over the 40 lessons in the student's language, so the personas argue from material the student has studied.
* Next.js and TypeScript, 55 API routes on Supabase (Postgres, auth). Each user's LLM spend is metered against a hard budget per billing cycle (HTTP 402), with daily rate limits per plan (429). Payments through Razorpay and Lemon Squeezy; 22 Playwright end-to-end suites.
* *Link:* Live Demo available at [boardroomiq-ai.com](https://boardroomiq-ai.com)

---

### **EDUCATION**
* **SRM University, Chennai**  
  *Bachelor of Technology in Computer Science and Engineering* (Graduated: 2019)  
  *Performance:* **85.09%** (First Class with Distinction)
