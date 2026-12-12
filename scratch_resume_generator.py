import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def create_resume():
    doc = Document()
    
    # 1. Page Margins (0.5 inches all around for maximum high-density single-column space)
    for section in doc.sections:
        section.top_margin = Inches(0.5)
        section.bottom_margin = Inches(0.5)
        section.left_margin = Inches(0.5)
        section.right_margin = Inches(0.5)
        
    # Pin the Heading 1 style and document defaults to Arial for every script: the default template's
    # theme maps East Asian text to MS Gothic, which ATS checkers flag as a non-standard font.
    for el in (doc.styles['Heading 1'].element, doc.styles['Normal'].element):
        rf = el.get_or_add_rPr().get_or_add_rFonts()
        for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            rf.set(qn(attr), "Arial")
        for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            rf.attrib.pop(qn(attr), None)
    for rf in doc.styles.element.iter(qn('w:rFonts')):
        for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            rf.attrib.pop(qn(attr), None)
        rf.set(qn("w:eastAsia"), "Arial")

    # Helper to add a clean, horizontal bottom border to paragraphs (for section headings)
    def add_bottom_border(paragraph, color_hex="1F4E79", size=12):
        pPr = paragraph._element.get_or_add_pPr()
        pBdr = OxmlElement('w:pBdr')
        bottom = OxmlElement('w:bottom')
        bottom.set(qn('w:val'), 'single')
        bottom.set(qn('w:sz'), str(size)) # 12 = 1.5 pt
        bottom.set(qn('w:space'), '4')
        bottom.set(qn('w:color'), color_hex)
        pBdr.append(bottom)
        pPr.append(pBdr)

    # Helper to add section headers
    def add_section_header(title):
        # Real Word "Heading 1" style so ATS parsers that read DOCX structure find each section.
        p = doc.add_paragraph(style='Heading 1')
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        
        r = p.add_run(title)
        r.italic = False
        # Heading 1 inherits theme fonts (incl. an East Asian one); pin every script to Arial.
        rFonts = r._element.get_or_add_rPr().get_or_add_rFonts()
        for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            rFonts.set(qn(attr), "Arial")
        for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            rFonts.attrib.pop(qn(attr), None)
        r.font.name = 'Arial'
        r.font.size = Pt(12)
        r.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79) # Primary Navy
        r.bold = True
        
        add_bottom_border(p, "1F4E79", 12)
        return p

    # Helper to add experience/project/education headers with tab stops
    def add_header_with_tabs(left_runs, right_text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(7)
        p.paragraph_format.space_after = Pt(1.5)
        p.paragraph_format.keep_with_next = True
        
        # Add tab stop at the right margin (7.5 inches for 0.5" margins on an 8.5" wide page)
        p.paragraph_format.tab_stops.add_tab_stop(Inches(7.5), alignment=WD_ALIGN_PARAGRAPH.RIGHT)
        
        for text, bold, italic in left_runs:
            r = p.add_run(text)
            r.font.name = 'Arial'
            r.font.size = Pt(10)
            r.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
            r.bold = bold
            r.italic = italic
            
        r_tab = p.add_run("\t")
        
        r_right = p.add_run(right_text)
        r_right.font.name = 'Arial'
        r_right.font.size = Pt(10)
        r_right.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        r_right.bold = True
        return p

    # Helper for adding job role paragraph
    def add_role_paragraph(role_text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        
        r = p.add_run(role_text)
        r.font.name = 'Arial'
        r.font.size = Pt(10)
        r.font.color.rgb = RGBColor(0x59, 0x59, 0x59) # Cool Grey / Secondary Accent
        r.italic = True
        return p

    # Helper for adding highly customized bullet points (narrow hang-indent)
    def add_bullet_point(bold_prefix, text_content):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.25)
        p.paragraph_format.first_line_indent = Inches(-0.15)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2.5)
        p.paragraph_format.line_spacing = 1.05
        
        # Custom elegant navy bullet symbol
        r_bullet = p.add_run("\u2022  ")
        r_bullet.font.name = 'Arial'
        r_bullet.font.size = Pt(9.5)
        r_bullet.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
        r_bullet.bold = True
        
        if bold_prefix:
            r_bold = p.add_run(bold_prefix)
            r_bold.font.name = 'Arial'
            r_bold.font.size = Pt(9.5)
            r_bold.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
            r_bold.bold = True
            
        r_text = p.add_run(text_content)
        r_text.font.name = 'Arial'
        r_text.font.size = Pt(9.5)
        r_text.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        return p

    # ==================== HEADER SECTION ====================
    p_name = doc.add_paragraph()
    p_name.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_name.paragraph_format.space_before = Pt(0)
    p_name.paragraph_format.space_after = Pt(2)
    p_name.paragraph_format.keep_with_next = True
    
    r_name = p_name.add_run("ARIHANT KUMAR JAIN")
    r_name.font.name = 'Arial'
    r_name.font.size = Pt(18)
    r_name.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
    r_name.bold = True
    
    p_contact = doc.add_paragraph()
    p_contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_contact.paragraph_format.space_before = Pt(0)
    p_contact.paragraph_format.space_after = Pt(8)
    p_contact.paragraph_format.keep_with_next = True
    
    contacts = [
        ("Email: ", "arihantjainn04@gmail.com"),
        ("Phone: ", "+91 7010459332"),
        ("LinkedIn: ", "linkedin.com/in/arihant-jain-ai"),
        ("GitHub: ", "github.com/techwizAJ"),
        ("Portfolio: ", "arihantjain.dev")
    ]
    
    for i, (label, val) in enumerate(contacts):
        r_lbl = p_contact.add_run(label)
        r_lbl.font.name = 'Arial'
        r_lbl.font.size = Pt(9.5)
        r_lbl.font.color.rgb = RGBColor(0x59, 0x59, 0x59)
        r_lbl.bold = True
        
        r_val = p_contact.add_run(val)
        r_val.font.name = 'Arial'
        r_val.font.size = Pt(9.5)
        r_val.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        
        if i == 1:
            p_contact.add_run("\n")
        elif i < len(contacts) - 1:
            r_sep = p_contact.add_run("  |  ")
            r_sep.font.name = 'Arial'
            r_sep.font.size = Pt(9.5)
            r_sep.font.color.rgb = RGBColor(0x59, 0x59, 0x59)

    # ==================== CORE SKILLS ====================
    add_section_header("CORE SKILLS")
    skills = [
        ("Languages: ", "Java (Core, Concurrency, Multithreading), Python, C++, Node.js, SQL"),
        ("Backend Frameworks: ", "Spring Boot, Spring Cloud (Microservices), Spring Security, Spring WebFlux (Reactive Stack)"),
        ("Distributed Systems & Storage: ", "Apache Kafka, Redis (Cache-Aside, Distributed Locks), MongoDB, MySQL, Elasticsearch, Azure Service Bus"),
        ("Systems Architecture: ", "Distributed Transactions (Saga Orchestration, ACID), Consistency Models (Eventual/Strong Consistency), High Availability, Scalability, Low Latency Systems, Idempotency, Fault Isolation (Resilience4j Circuit Breakers, Bulkheads, Rate Limiters), Observability (OpenTelemetry, Prometheus, ELK Stack, Zipkin, JProfiler)"),
        ("AI Systems: ", "Multi-Agent Systems, LangGraph (Orchestration & State Management), Retrieval-Augmented Generation (RAG) Pipelines, Knowledge Graphs, Semantic Vector Search, Claude / OpenAI LLM Integration"),
        ("Cloud & DevOps: ", "AWS, Azure, Docker, Kubernetes, Terraform, Jenkins, CI/CD, Liquibase Schema Migration")
    ]
    for category, items in skills:
        p_skill = doc.add_paragraph()
        p_skill.paragraph_format.space_before = Pt(0)
        p_skill.paragraph_format.space_after = Pt(2.5)
        p_skill.paragraph_format.line_spacing = 1.05
        
        r_bullet = p_skill.add_run("\u2022  ")
        r_bullet.font.name = 'Arial'
        r_bullet.font.size = Pt(9.5)
        r_bullet.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
        r_bullet.bold = True
        
        r_cat = p_skill.add_run(category)
        r_cat.font.name = 'Arial'
        r_cat.font.size = Pt(9.5)
        r_cat.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        r_cat.bold = True
        
        r_items = p_skill.add_run(items)
        r_items.font.name = 'Arial'
        r_items.font.size = Pt(9.5)
        r_items.font.color.rgb = RGBColor(0x33, 0x33, 0x33)

    # ==================== WORK EXPERIENCE ====================
    add_section_header("WORK EXPERIENCE")
    
    # 1. WISSEN TECHNOLOGY
    wissen_left = [
        ("WISSEN TECHNOLOGY", True, False),
        (" | Client: ", False, False),
        ("MORGAN STANLEY", True, False),
        (" | Bengaluru, India", False, False)
    ]
    add_header_with_tabs(wissen_left, "June 2025 – Present")
    add_role_paragraph("Senior Software Engineer")
    
    add_bullet_point("", 
                     "Built the Agentic Flow Accelerator, a multi-agent platform that automates market onboarding (legal entities, depositories, agent accounts). Its event-driven generators write the Liquibase schema migrations and pull requests for each new market, which took onboarding from 3 weeks to about 10 minutes with zero schema drift.")
    
    add_bullet_point("", 
                     "Fixed the scalability of an insert-heavy exception-management service that hit 100% CPU and crashed at about 1,000 calls. Replaced the clustered-index write path with a lightweight view, tuned Azure Service Bus session consumers to end session timeouts, and batched inserts into one transaction. It now takes 300,000 calls in under 5 minutes.")
    
    add_bullet_point("", 
                     "Created a diagnostics system for cross-border trade breaks. A distributed engine indexes database and legacy mainframe ledger streams, and a multi-agent framework with a RAG pipeline and a knowledge graph finds each break and its root cause. Investigations that took the desk weeks now take under 5 minutes.")
    
    add_bullet_point("", 
                     "Led the migration of Morgan Stanley's legacy trade-scoping rules to a market-driven rules engine. The rule base is 85% less complex, which made scoping more reliable and lowered settlement risk.")
    
    add_bullet_point("", 
                     "Owned the settlements adapter and Azure Bridge in the global trade settlement platform (CREST, DTC and other markets, 1.5M+ transactions a day) and worked on the settlements core and Trade Capture Interface. Delivered trapped internalisation and prime brokerage segregation (the regulatory move of client assets into segregated accounts in DTC markets). Added saga coordination and idempotent ingestion filters.")

    # 2. TATA CONSULTANCY SERVICES (TCS)
    tcs_left = [
        ("TATA CONSULTANCY SERVICES (TCS)", True, False),
        (" | Client: ", False, False),
        ("ERICSSON", True, False),
        (" | Chennai, India", False, False)
    ]
    add_header_with_tabs(tcs_left, "April 2022 – June 2025")
    add_role_paragraph("Systems Engineer")
    
    add_bullet_point("", 
                     "Moved a core telecom provisioning microservice off synchronous HTTP polling onto an event-driven design with Apache Kafka and a Redis cache-aside layer. p99 latency fell from 12 seconds to 40 ms, with eventual consistency kept between MongoDB and the relational stores.")
    
    add_bullet_point("", 
                     "Designed the Kafka event schema and partitioning (custom partitioners, consumer-group scaling, backpressure handling). It carried telemetry bursts of 100k+ RPS without losing a message.")
    
    add_bullet_point("", 
                     "Rewrote blocking legacy APIs as reactive streams with Spring WebFlux and CompletableFuture, so the service handled 5x more concurrent connections at peak load.")
    
    add_bullet_point("", 
                     "Added Resilience4j circuit breakers, bulkheads and rate limiters so one failing downstream provisioning system could not cascade into the rest. Secured the APIs with Spring Security and OIDC/OAuth 2.0 against Azure Active Directory.")

    # 3. HIGHRADIUS TECHNOLOGIES
    hr_left = [
        ("HIGHRADIUS TECHNOLOGIES", True, False),
        (" | Hyderabad, India", False, False)
    ]
    add_header_with_tabs(hr_left, "January 2019 – March 2022")
    add_role_paragraph("Technical Consultant")
    
    add_bullet_point("", 
                     "Built a configurable rule engine that parses and matches incoming accounts-receivable data. Straight-through payment reconciliation rose from 20% to 80% for enterprise clients, and manual AR aging cycles dropped 70%.")
    
    add_bullet_point("", 
                     "Wrote the bank-statement ingestion pipeline: streaming parsers for BAI2 and MT940 that handled 500MB+ files, with transactional isolation and duplicate detection.")
    

    
    add_bullet_point("", 
                     "Mentored 10+ junior engineers and set the team's code quality metrics, JUnit/Mockito test suites in CI/CD, and system design guidelines.")

    # ==================== KEY PROJECTS ====================
    add_section_header("KEY PROJECTS")
    
    p1_left = [
        ("BoardroomIQ", True, False),
        (" | Solo project", False, False)
    ]
    add_header_with_tabs(p1_left, "Live Demo: boardroomiq-ai.com")
    add_bullet_point("", 
                     "AI coach for consulting case interviews: 100 cases, 40 lessons, and a Boardroom Arena where four AI personas (CFO, Bear, Bull, Activist) push back on the user's thesis round by round.")
    add_bullet_point("", 
                     "The Arena is a LangGraph state graph: a retrieval step, then the CFO, Bear, Bull and Activist in turn, each streamed from the Claude API and each reading the replies before it. Retrieval (RAG) is BM25 over the 40 lessons in the student's language, so the personas argue from material the student has studied.")
    add_bullet_point("", 
                     "Next.js and TypeScript, 55 API routes on Supabase (Postgres, auth). Each user's LLM spend is metered against a hard budget per billing cycle (HTTP 402), with daily rate limits per plan (429). Payments through Razorpay and Lemon Squeezy; 22 Playwright end-to-end suites.")

    # ==================== EDUCATION ====================
    add_section_header("EDUCATION")
    
    def add_education_item(left_runs, right_text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2.5)
        p.paragraph_format.keep_with_next = True
        
        p.paragraph_format.tab_stops.add_tab_stop(Inches(7.5), alignment=WD_ALIGN_PARAGRAPH.RIGHT)
        
        for text, bold, italic in left_runs:
            r = p.add_run(text)
            r.font.name = 'Arial'
            r.font.size = Pt(9.5)
            r.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
            r.bold = bold
            r.italic = italic
            
        r_tab = p.add_run("\t")
        
        r_right = p.add_run(right_text)
        r_right.font.name = 'Arial'
        r_right.font.size = Pt(9.5)
        r_right.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        r_right.bold = True
        return p

    srm_left = [
        ("SRM University, Chennai", True, False),
        (", ", False, False),
        ("Bachelor of Technology in Computer Science and Engineering", False, True),
        (" (2019)", False, False)
    ]
    add_education_item(srm_left, "85.09% (Distinction)")
    

    # Ensure output directory exists and save document
    output_path = "/home/arihantk/AI/arihant-portfolio/210809CS5486362.docx"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    doc.save(output_path)
    print(f"Resume saved successfully to {output_path}")

if __name__ == "__main__":
    create_resume()
