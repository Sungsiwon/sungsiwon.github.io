*Disclosure: I work at INTERX, a Korean manufacturing AI company (founded 2020). This article is my personal reading of Korean statutes and Korean and EU government publications as of 23 November 2026. **It is not legal advice.** Check the primary texts and the official help desks for your own case.*

**Most AI used in factories for quality inspection or process optimization does not fall directly into the "high-impact AI" areas listed in Korea's AI Basic Act.** Article 2(4) of the Act lists the areas: energy supply, drinking-water production, healthcare, medical devices, nuclear facilities, biometric analysis for criminal investigation, hiring and loan decisions, transport, public services, student assessment, and others set by presidential decree. Manufacturing is not one of them. **Three kinds of factory AI still deserve a closer look:** AI used for hiring or HR evaluation, AI tied to people's physical safety, and AI built into machines you sell in the EU.

Key dates:

- **2 February 2025:** EU AI Act prohibitions apply, including emotion recognition in the workplace.
- **22 January 2026:** Korea's AI Basic Act and its Enforcement Decree take effect, with a regulatory grace period of at least one year.
- **2 December 2027:** EU rules for high-risk AI in Annex III areas, including employment and worker management, apply.
- **2 August 2028:** EU rules for high-risk AI embedded in products under Annex I, including machinery, apply.

<figure><img src="/assets/ai-basic-act-high-impact-ai-manufacturing.jpg" alt="A small robot and a worker in a hard hat reading a book with shield, check mark, and eye icons together in a factory, with a balance scale nearby" width="1280" height="720" loading="lazy"><figcaption>Reading the rules early makes factory AI easier to use with confidence</figcaption></figure>

## How Korea decides what is "high-impact"

According to Korea's Ministry of Science and ICT (21 January 2026), the Enforcement Decree looks at two things together: whether the AI is used in an area the Act lists, and how serious the risk is. **Where a person is involved in the final decision, the system is treated as controllable and excluded from high-impact AI.** For a factory, that one design choice, a human making the final call, is directly relevant.

If the answer is unclear, Article 33 says an AI business operator must review in advance whether its AI is high-impact. It may also ask the Minister to confirm. Under Article 25 of the Enforcement Decree, the ministry replies within 30 days, extendable once by 30 days, and an operator who disagrees can ask for a re-check. The government also runs an AI Basic Act help desk. The National Information Society Agency (NIA) publishes five guidelines, including one on judging high-impact AI, last revised on 29 April 2026.

## Who carries the obligations?

The Act places duties on "AI business operators". These are developers who provide AI, and users of AI who provide AI products or services to others. People who receive those products or services are defined separately as users. How this applies to a manufacturer that only uses AI internally and does not provide AI products or services to anyone else needs case-by-case judgment. When in doubt, the confirmation procedure and the help desk exist for exactly this.

## When it actually bites

Korea's Act took effect on 22 January 2026, but the ministry announced a grace period of at least one year. During it, fact-finding investigations and fines are in a guidance phase, and investigations are reserved for exceptional cases such as loss of life or human-rights violations. A separate "safety" obligation targets only frontier systems. One of its conditions is cumulative training compute of 10^26 FLOPs or more, so it is far from typical factory AI. Transparency duties, such as telling users in advance that a high-impact or generative AI is involved, apply to operators who provide such products or services.

## The EU side, for exporters

The EU AI Act, Regulation (EU) 2024/1689, entered into force on 1 August 2024. The "AI Omnibus" amendments entered into force on 27 July 2026 and changed the timeline for high-risk systems. According to the European Commission:

- High-risk AI embedded in physical products listed in Annex I, such as **machinery, toys, and lifts**, falls under the rules from **2 August 2028**.
- High-risk use cases in Annex III, including **employment and the management of workers**, fall under the rules from **2 December 2027**.
- **Emotion recognition in workplaces** has been prohibited since February 2025.
- The Omnibus also **clarifies how the AI Act interacts with the EU Machinery Regulation**, to avoid duplicated requirements.

## What to do now

1. **List every AI system** you use or plan to use: inspection, process control, HR tools, internal chatbots.
2. **Mark whether a person makes the final decision** for each one.
3. **Mark whether you provide AI products or services to outside customers,** and whether you export to or operate in the EU.
4. **Check the unclear items** against the NIA guidelines or with the help desk.

A side-by-side table of factory AI types against Korean and EU rules is in the [Korean version of this post](/ko/ai-basic-act-high-impact-ai-manufacturing/).

## Sources
- Korea Law Information Center, AI Basic Act, Article 2 (Definitions) (Korean): https://www.law.go.kr/법령/인공지능발전과신뢰기반조성등에관한기본법/제2조
- Same Act, Article 33 (Confirmation of high-impact AI) (Korean): https://www.law.go.kr/법령/인공지능발전과신뢰기반조성등에관한기본법/제33조
- Enforcement Decree, Article 25 (Korean): https://www.law.go.kr/lsLinkCommonInfo.do?chrClsCd=010202&lspttninfSeq=198079
- Ministry of Science and ICT, "AI Basic Act takes effect on the 22nd" (2026-01-21, Korean): https://www.korea.kr/news/policyNewsView.do?newsId=148958380
- NIA, AI Basic Act guidelines (Korean): https://nia.or.kr/site/nia_kor/ex/bbs/View.do?bcIdx=28987&cbIdx=99835
- European Commission, "AI Act": https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
- European Commission, "AI Omnibus enters into force" (2026-07-27): https://digital-strategy.ec.europa.eu/en/news/ai-omnibus-enters-force

*I work at INTERX, a Korean manufacturing AI company (founded 2020). Views are my own. Not legal advice.*
