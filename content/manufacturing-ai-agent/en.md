*Disclosure: I work as a principal researcher (service planning) at INTERX, a Korean manufacturing AI company founded in 2020. This article is my personal summary based on recent research papers, the ISA-95 standard, and Korean government releases; it does not represent my employer's official position.*

**An AI agent is an AI system that takes a goal, works out the steps, and uses tools to act, not just answer.** A 2025 concept review for manufacturing (Ren Y. et al.) describes AI agents as "autonomous systems designed to perceive, reason, and act within dynamic environments," and notes that their definitions, capability boundaries, and practical applications in smart manufacturing remain unclear. A chatbot gives you an answer. An agent tries to carry a task through several steps, such as drafting a production plan or checking delivery risk.

Three terms to know first:

- **Chatbot**: answers questions and summarizes documents. People take the action.
- **AI agent**: plans multiple steps toward a goal and calls tools such as system queries or document drafting.
- **Agentic AI**: in the same review, a concept emphasizing adaptability and goal-directed autonomy in dynamic, complex environments. The terminology is still settling.

<figure><img src="/assets/manufacturing-ai-agent.jpg" alt="A small robot holding a clipboard points at task tiles on a table while a manager beside it holds a green check button" width="1280" height="720" loading="lazy"><figcaption>The agent organizes the work; a person still presses the approve button</figcaption></figure>

## Agents compared with MES, RPA, and chatbots

- **MES automation** manages production execution (work orders, results, traceability) through predefined workflows. It is precise and traceable but slow to change.
- **RPA** repeats fixed, rule-based screen tasks. It is fast for simple repetition but breaks when screens change.
- **Chatbots** answer, summarize, and draft. They are easy to start with but can hallucinate, and they do not act.
- **AI agents** go from goal to plan to tool calls to results. They are good at tying several systems together, but they add the risk of wrong *actions*, so permission design is essential.

Agents do not replace MES. Existing systems such as MES and ERP become the tools an agent reads from and writes to.

## What agents are being used for

In June 2026, Korea's Ministry of Trade, Industry and Resources said its AI agent program would develop and pilot agents in seven areas, including production planning, supply chain management, safety and environment, and product design. About 90 companies applied and 10 were selected. In the ministry's February demand survey, companies asked for agents in production planning, business planning, marketing, and delivery management. Current demand sits between the office and the shop floor, not in direct machine control.

In March 2026, three Korean ministries issued a joint notice for their AI transformation programs. Each included agent work: manufacturing agents for production planning, supply chain, and inventory (Trade, Industry and Resources), agentic AI development (Science and ICT), and multi-agent systems for small businesses (SMEs and Startups).

*The company I work for has previously taken part in government-funded manufacturing AI programs. This post does not endorse any specific program or vendor.*

## Should an agent change machine settings?

Not at first. An October 2026 overview of industrial agentic AI (Ren L. et al.) notes that dynamic environments, complex physical constraints, and stringent reliability requirements hinder the direct deployment of general-purpose agents in smart manufacturing. A survey of human-agent collaboration (Zou et al., 2025) points out that fully autonomous LLM agents still face hallucination, difficulty with complex tasks, and safety risks. Adding human information, feedback, or control improves performance, reliability, and safety. Start with **propose → human approval → apply**.

## Connecting agents to MES and ERP

The ISA-95 standard divides enterprise systems into business planning (Level 4, such as ERP), manufacturing operations (Level 3, such as MES), and control (Level 2 and below). Before connecting an agent, write down which levels it reads from, which it writes to, and who approves each write. Most teams should start with read access at Levels 4 and 3 and leave Level 2 writes for last.

## FAQ

### Q1. What do AI agents actually do in factories?

**For now, mostly planning, coordination and document work.** Korea's Ministry of Trade, Industry and Resources said in June 2026 that its AI agent program develops and pilots agents in seven areas, including production planning, supply chain management, safety and environment, and product design, and that 10 of about 90 applicant companies were selected. In the same announcement, it listed production planning, business planning, marketing and delivery management as the areas companies asked for in a February demand survey. In other words, current demand is concentrated on judgment work "between the office and the shop floor," rather than on directly operating machines.

### Q2. How is an AI agent different from a chatbot?

**Whether it takes action.** A chatbot answers "Which orders are at risk of missing next week's delivery date?" and stops there. An agent looks up orders, inventory and machine schedules, drafts a list of at-risk orders and a rescheduling proposal, and, once approved, goes on to notify the people in charge. That is why agents come with permission design: what they may look up, and what they may execute.

### Q3. Should an AI agent change machine settings directly?

**Not at first.** An October 2026 paper on industrial agentic AI (Ren L. et al.) concludes that dynamic environments, complex physical constraints and strict reliability requirements make it hard to deploy general-purpose agents in industrial settings as they are. A survey on human-agent collaboration (Zou et al.) likewise finds that fully autonomous agents carry risks of hallucination, complexity and safety, and that collaboration in which people add information, feedback and control improves performance, reliability and safety. Machine control is safest when it starts as "proposal → human approval → apply."

### Q4. What is needed to connect agents to MES and ERP?

**Define read and write permissions separately for each system level.** The ISA-95 standard from the International Society of Automation (ISA) divides enterprise systems into business (Level 4, such as ERP), manufacturing operations (Level 3, such as MES) and control (Level 2 and below), and defines the information exchanged between them. When connecting an agent, first lay out in a table (1) which level's data it reads, (2) which level it writes to, and (3) who approves before it writes. Usually you start by reading Levels 4 and 3; writing to Level 2 (control) comes last.

### Q5. Are there government support programs?

**Yes. In 2026, three ministries all launched agent programs.** According to a Ministry of Trade, Industry and Resources announcement on 2026-03-12, the trade and industry ministry (manufacturing agents for production planning, supply chain, inventory and more), the Ministry of Science and ICT (agentic AI) and the Ministry of SMEs and Startups (multi-agent systems for SMEs) issued a joint call for their AX programs. In January 2025, the trade and industry ministry had also included AI agents linked with digital twins among its "10 tasks for spreading industrial AI." Calls change every year, so check the ministries' and agencies' notices directly.

### Q6. Where should our company start?

**Start with one repetitive "look up, organize, report" task.** The starting order is as follows.

1. Pick one repetitive "look up, organize, report" task, such as listing at-risk orders or drafting a production plan.
2. Check that the systems and data it needs can be connected and are up to date.
3. Build a permission table: read, draft, or forbidden, system by system.
4. Put a human approval step and a log in front of every action.
5. Compare time spent and missed items against the current way, using the same baseline.
6. Catalogue error types, then expand to the next task.

The original Korean post: https://blog.naver.com/sangza40/224509365350

## Sources
- Ren Y., Liu Y., Ji T., Xu X., "AI Agents and Agentic AI-Navigating a Plethora of Concepts for Future Manufacturing," arXiv:2507.01376 (2025-07-02): https://arxiv.org/abs/2507.01376
- Ren L. et al., "Industrial Agentic AI: LLM-Driven New-Generation Agents for Smart Manufacturing," arXiv:2610.26941 (2026-10-18): https://arxiv.org/abs/2610.26941
- Zou H. P. et al., "LLM-Based Human-Agent Collaboration and Interaction Systems: A Survey," arXiv:2505.00753 (2025-05-01): https://arxiv.org/abs/2505.00753
- ISA, "ISA-95 Standard: Enterprise-Control System Integration": https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard
- Ministry of Trade, Industry and Resources (Korea), joint AX program notice (2026-03-12, Korean): https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/171583/view
- Ministry of Trade, Industry and Resources (Korea), M.AX program launch (2026-06-23, Korean): https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/171952/view

*I work as a principal researcher (service planning) at INTERX, a Korean manufacturing AI company founded in 2020. Views are my own.*
