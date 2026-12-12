# ARIHANT KUMAR JAIN
**Email:** arihantjainn04@gmail.com | **Phone:** +91 7010459332  
**LinkedIn:** [linkedin.com/in/arihant-jain-ai](https://linkedin.com/in/arihant-jain-ai) | **GitHub:** [github.com/techwizAJ](https://github.com/techwizAJ) | **Portfolio:** [arihantjain.dev](https://arihantjain.dev)  

---

### **CORE SKILLS**
* **Languages:** Java (Core, Concurrency, Multithreading), Python, C++, Node.js, SQL
* **Backend Frameworks:** Spring Boot, Spring Cloud (Microservices), Spring Security, Spring WebFlux (Reactive Stack)
* **Distributed Systems & Storage:** Apache Kafka, Redis (Cache-Aside, Distributed Locks), MongoDB, MySQL, Elasticsearch, Azure Service Bus
* **Systems Architecture:** Distributed Transactions (Saga Orchestration, ACID), Consistency Models (Eventual/Strong Consistency), High Availability, Low Latency Systems, Idempotency Engineering, Fault Isolation (Resilience4j Circuit Breakers, Bulkheads, Rate Limiters), Observability (OpenTelemetry, Prometheus, ELK Stack, Zipkin, JProfiler)
* **AI & Next-Gen Systems:** Multi-Agent Systems, LangGraph (Orchestration & State Management), Retrieval-Augmented Generation (RAG) Pipelines, Knowledge Graphs, Semantic Vector Search, Claude / OpenAI LLM Integration
* **Cloud & DevOps:** AWS, Azure, Docker, Kubernetes, Terraform, Jenkins, CI/CD, Liquibase Schema Migration

---

### **PROFESSIONAL EXPERIENCE**

#### **WISSEN TECHNOLOGY | Client: MORGAN STANLEY** | Bengaluru, India
*Senior Software Engineer* | *June 2025 – Present*
* **Agentic Flow Accelerator Platform:** Owned the development of a meta-orchestration platform utilizing autonomous multi-agent workflows to automate market onboarding (legal entities, depositories, agent accounts). Built event-driven compilation engines that dynamically generate schema migrations (Liquibase) and pull requests, compressing the onboarding pipeline from **3 weeks to ~10 minutes** with zero schema drift.
* **Exception Manager Scalability:** Re-engineered an insert-heavy exception-management service that hit 100% CPU and crashed at ~1,000 calls. Replaced the clustered-index write path with a lightweight view, tuned Azure Service Bus session consumers to eliminate session timeouts, and moved to batched ingestion committed in a single transaction, scaling the service to **300,000 calls in under 5 minutes**.
* **Agentic Reconciliation Intelligence System:** Implemented a distributed data-aggregation and log-analysis engine to index multi-system database and legacy mainframe ledger streams (processing high-volume events). Integrated a RAG pipeline and Knowledge Graphs into a multi-agent diagnostic framework. Automated break detection and root-cause analysis, compressing cross-border trade desk investigations from **weeks to <5 minutes**.
* **Global Market Scoping Engine:** Led the migration of Morgan Stanley’s legacy trade-scoping rules system to a market-driven rules engine. Reduced overall rule-base complexity by **85%**, improving the system's reliability and reducing transactional settlement risk.
* **High-Availability Settlement Pipelines:** Owned the settlements adapter and Azure Bridge components, and contributed to the settlements core and Trade Capture Interface, of the global trade settlement infrastructure across markets including CREST and DTC, safely processing **1.5M+ transactions daily**. Delivered business functions including trapped internalisation and prime brokerage segregation (regulatory movement of assets to segregated client accounts in DTC markets). Implemented saga coordination and idempotent ingestion filters.

#### **TATA CONSULTANCY SERVICES (TCS) | Client: ERICSSON** | Chennai, India
*Systems Engineer* | *April 2022 – June 2025*
* **Core Microservice Refactoring & Latency Optimization:** Led migration of a core telecommunications provisioning microservice to an event-driven architecture. Replaced synchronous HTTP polling with a high-throughput data ingestion pipeline using **Apache Kafka** and a distributed **Redis cache-aside topology**. Slashed **p99 latency from 12 seconds to 40 milliseconds** while enforcing eventual consistency models between MongoDB and relational data stores.
* **High-Throughput Messaging & Scaling:** Designed Kafka event schema and deployed a partitioned messaging backbone using Kafka, configured with custom partitioners, consumer group scaling, and backpressure handling. Supported throughput scaling of **100k+ RPS** during peak telemetry traffic bursts without message loss.
* **Asynchronous Execution & Concurrency:** Migrated legacy synchronous APIs into non-blocking, reactive asynchronous streams (using Spring WebFlux/CompletableFuture), improving concurrent connection handling by **5x** under peak telecommunication workloads.
* **Fault Isolation & Resilience:** Implemented system resilience patterns utilizing Resilience4j (Circuit Breakers, Bulkheads, and Rate Limiters) to prevent cascading failures across downstream provisioning networks. Integrated Azure Active Directory (AD) with OIDC/OAuth 2.0 and Spring Security to enforce enterprise-grade API security.

#### **HIGHRADIUS TECHNOLOGIES** | Hyderabad, India
*Technical Consultant* | *January 2019 – March 2022*
* **Configurable Rule-Engine Framework:** Built a configurable rule-engine framework to parse and match incoming accounts receivable data. Elevated straight-through payment reconciliation automation from **20% to 80%** for enterprise clients, reducing manual accounts-receivable aging cycles by **70%**.
* **Financial File Ingestion Pipeline:** Implemented a high-volume financial parsing and ingestion pipeline supporting standard global banking formats (**BAI2 and MT940**). Developed streaming parsers that processed **500MB+ banking statement files** with transactional isolation and duplicate detection.
* **Mentoring & Technical Leadership:** Mentored a cross-functional team of **10+ junior software engineers**, standardizing code quality metrics, CI/CD automated test suites (JUnit/Mockito), and robust system design best practices.

---

### **KEY PROJECTS**

#### **BoardroomIQ | Solo-Built AI Coach for Consulting Case Interviews**
* *Product:* A live AI coach for consulting case interviews: 100 cases, 40 lessons, and a Boardroom Arena where four AI personas (CFO, Bear, Bull, Activist) challenge the user's thesis round by round.
* *AI Architecture:* Orchestrated the Arena as a LangGraph state graph (retrieve, then CFO, Bear, Bull, Activist), streaming each persona from the Claude API with every persona reading the earlier replies; RAG over 40 Learn lessons (BM25, in the student's language) grounds each challenge in what the student studied.
* *Systems Engineering:* Next.js and TypeScript with 55 API routes on Supabase (Postgres, auth). Per-user LLM spend metering with a hard budget per billing cycle (HTTP 402) and per-plan daily rate limits (429); payments via Razorpay and Lemon Squeezy; 22 Playwright end-to-end test suites.
* *Link:* Live Demo available at [boardroomiq-ai.com](https://boardroomiq-ai.com)

---

### **EDUCATION**
* **SRM University, Chennai**  
  *Bachelor of Technology in Computer Science and Engineering* (Graduated: 2019)  
  *Performance:* **85.09%** (First Class with Distinction)
