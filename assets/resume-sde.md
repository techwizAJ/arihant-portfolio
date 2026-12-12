# ARIHANT KUMAR JAIN
**Email:** arihantjainn04@gmail.com | **Phone:** +91 8939258516  
**LinkedIn:** [linkedin.com/in/arihant-jain-ai](https://linkedin.com/in/arihant-jain-ai) | **GitHub:** [github.com/techwizAJ](https://github.com/techwizAJ) | **Portfolio:** [arihantjain.dev](https://arihantjain.dev)  

---

### **PROFILE SUMMARY**
**Senior Software Engineer** with **7+ years** of hands-on experience developing and scaling distributed ledger, transactional, and AI platforms. Experienced in optimizing p99 latency in high throughput environments, resolving distributed state challenges, and integrating multi-agent workflows. Proven track record of supporting zero-downtime microservice migrations, contributing to resilient high volume transactional workflows, and cutting operational latency. Strong background in Java/Spring ecosystem, Kafka event-driven backbones, caching topologies, and robust system-level consistency models.

---

### **CORE SKILLS**
* **Languages:** Java (Core, Concurrency, Multithreading), Python, C++, Node.js, SQL
* **Backend Frameworks:** Spring Boot, Spring Cloud, Spring Security, Spring WebFlux (Reactive Stack)
* **Distributed Systems & Storage:** Apache Kafka, Redis (Cache-Aside, Distributed Locks), MongoDB, MySQL, Elasticsearch, Azure Service Bus
* **Systems Architecture:** Distributed Transactions (Saga Orchestration, Event Sourcing, ACID), Consistency Models (Eventual/Strong Consistency, Linearizability), High Availability, Idempotency Engineering, Fault Isolation (Resilience4j Circuit Breakers, Bulkheads, Rate Limiters), Observability (OpenTelemetry, Prometheus, ELK Stack, Zipkin, JProfiler)
* **AI & Next-Gen Systems:** Multi-Agent Systems, LangGraph (Orchestration & State Management), Retrieval-Augmented Generation (RAG) Pipelines, Knowledge Graphs, Semantic Vector Search, Claude / OpenAI LLM Integration
* **Cloud & DevOps:** AWS, Azure, Docker, Kubernetes, Terraform, Jenkins, CI/CD, Liquibase Schema Migration

---

### **PROFESSIONAL EXPERIENCE**

#### **WISSEN TECHNOLOGY | Client: MORGAN STANLEY** | Banglore, India
*Senior Software Engineer* | *June 2025 – Present*
* **Agentic Flow Accelerator Platform:** Owned the development of a meta-orchestration platform utilizing autonomous multi-agent workflows to automate market onboarding (legal entities, depositories, agent accounts). Built event-driven compilation engines that dynamically generate schema migrations (Liquibase) and pull requests, compressing the onboarding pipeline from **3 weeks to ~10 minutes** with zero schema drift.
* **Exception Manager Scalability:** Re-engineered an insert-heavy exception-management service that hit 100% CPU and crashed at ~1,000 calls. Replaced the clustered-index write path with a lightweight view, tuned Azure Service Bus session consumers to eliminate session timeouts, and moved to batched ingestion committed in a single transaction, scaling the service to **300,000 calls in under 5 minutes**.
* **Agentic Reconciliation Intelligence System:** Implemented a distributed data-aggregation and log-analysis engine to index multi-system database and legacy mainframe ledger streams (processing high-volume events). Integrated a RAG pipeline and Knowledge Graphs into a multi-agent diagnostic framework. Automated break detection and root-cause analysis, compressing cross-border trade desk investigations from **weeks to <5 minutes**.
* **Global Market Scoping Engine:** Led the migration of Morgan Stanley’s legacy trade-scoping rules system to a market-driven rules. Reduced overall rule-base complexity by **85%**, improving the system's reliability and reducing transactional settlement risk.
* **High-Availability Settlement Pipelines:** Owned the settlements adapter and Azure Bridge components, and contributed to the settlements core and Trade Capture Interface, of the global trade settlement infrastructure across markets including CREST and DTC, safely processing **1.5M+ transactions daily**. Delivered business functions including trapped internalisation and prime brokerage segregation (regulatory movement of assets to segregated client accounts in DTC markets). Implemented saga coordinator, distributed transactional consensus, and idempotent ingestion filters.

#### **TATA CONSULTANCY SERVICES (TCS) | Client: ERICSSON** | Chennai, India
*Systems Engineer* | *April 2022 – June 2025*
* **Core Microservice Refactoring & Latency Optimization:** Led migration of a core telecommunications provisioning microservice to an event-driven architecture. Replaced synchronous HTTP polling with a high-throughput data ingestion pipeline using **Apache Kafka** and a distributed **Redis cache-aside topology**. Slashed **p99 latency from 12 seconds to 40 milliseconds** while enforcing eventual consistency models between MongoDB and relational data stores.
* **High-Throughput Messaging & Scaling:** Designed Kafka event schema and deployed a partitioned messaging backbone using Kafka, configured with custom partitioners, consumer group scaling, and backpressure handling. Supported throughput scaling of **100k+ RPS** during peak telemetry traffic bursts without message loss.
* **Asynchronous Execution & Concurrency:** Migrated legacy synchronous APIs into non-blocking, reactive asynchronous streams (using Spring WebFlux/CompletableFuture), improving concurrent connection handling by **5x** under peak telecommunication workloads.
* **Fault Isolation & Resilience:** Implemented system resilience patterns utilizing Resilience4j (Circuit Breakers, Bulkheads, and Rate Limiters) to prevent cascading failures across downstream provisioning networks. Integrated Azure Active Directory (AD) with OIDC/OAuth 2.0 and Spring Security to enforce enterprise-grade API security.

#### **HIGHRADIUS TECHNOLOGIES** | Hyderabad, India
*Technical Consultant (Growth Path: Intern to TC)* | *January 2019 – March 2022*
* **Promotion Timeline:** Promoted 4 times within a 3-year tenure, progressing from:
  * *Technical Consultant* (Oct 2021 – Mar 2022)
  * *Associate Technical Consultant* (Jul 2020 – Nov 2021)
  * *Associate Software Engineer* (May 2019 – Jun 2020)
  * *Software Development Intern* (Jan 2019 – Apr 2019)
* **Configurable Rule-Engine Framework:** Built a configurable rule-engine framework to parse and match incoming accounts receivable data. Elevated straight-through payment reconciliation automation from **20% to 80%** for enterprise clients, reducing manual accounts-receivable aging cycles by **70%**.
* **Financial File Ingestion Pipeline:** Implemented a high-volume financial parsing and ingestion pipeline supporting standard global banking formats (**BAI2 and MT940**). Developed streaming parsers that processed **500MB+ banking statement files** with transactional isolation and duplicate detection.
* **Technical Leadership:** Mentored a cross-functional team of **10+ junior software engineers**, standardizing code quality metrics, CI/CD automated test suites (JUnit/Mockito), and robust system design best practices.

---

### **KEY PROJECTS**

#### **BoardroomIQ AI | Solo-Built AI Strategy Platform**
* *System Overview:* A high-performance strategy simulation platform featuring autonomous multi-agent boardrooms.
* *Distributed & AI Architecture:* Engineered using a hierarchical agent architecture (orchestrated via **LangGraph** and powered by Claude LLM API) where individual personas (CFO, Bear, Bull, Activist) debate corporate actions using deep **Retrieval-Augmented Generation (RAG)** context.
* *Systems Engineering:* Leveraged Redis for distributed state management and session caching, ensuring low-latency agent turn-taking and context window compression. Designed an asynchronous job queue using Node.js to manage concurrency spikes during heavy simulated debates. Built dynamic evaluation nodes that calculate, track, and score user strategy performance across 8 dimensions in real-time.
* *Link:* Live Demo available at [boardroomiq-ai.com](https://boardroomiq-ai.com)

#### **Treasury Infrastructure Platform | Open-Source Distributed Financial Infrastructure**
* *System Overview:* A high-throughput, enterprise-grade financial ledger and cash-visibility engine.
* *Architecture:* Engineered with **Spring Boot** and **MySQL** to handle distributed transactional integrity across multi-region accounting ledgers.
* *Systems Engineering:* Implemented strict transactional auditing, double-entry bookkeeping constraints, Saga orchestration to handle multi-step payment settlements, and idempotent API endpoints to guarantee zero double-spend or duplicate billing events under network failures.
* *Link:* Source available at [github.com/techwizAJ/TreasuryApplication](https://github.com/techwizAJ/TreasuryApplication)

---

### **EDUCATION**
* **SRM University, Chennai**  
  *Bachelor of Technology in Computer Science and Engineering* (Graduated: 2019)  
  *Performance:* **85.09%** (First Class with Distinction)
* **Sri Chaitanya Junior College, Hyderabad**  
  *Higher Secondary Certificate (12th Grade)* (Graduated: 2015)  
  *Performance:* **90.3%**
* **Slate The School, Hyderabad**  
  *Secondary School Certificate (10th Grade)* (Graduated: 2013)  
  *Performance:* **9.3 GPA**
