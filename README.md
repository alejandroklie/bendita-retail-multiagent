# Bendita Retail Multi-Agent Operations Control 🤖📊

A simulated multi-agent AI orchestration system designed for high-end fashion retail e-commerce. Powered by **Claude (Anthropic API)**, this project demonstrates how specialized AI agents can autonomously collaborate, share operational data, and resolve cross-departmental crises to protect capital and maximize ad-spend ROI.

## 🏢 Business Context & Problem Solved
In modern retail operations, departments often operate in silos. A critical breakdown occurs when Marketing scales paid traffic for an item that Logistics knows is facing supplier delays or low safety stock—resulting in wasted ad spend and poor customer retention. 

This system acts as an **AI Executive Board** where specialized Claude instances evaluate risks from both supply chain and growth perspectives simultaneously to deliver an optimized directive.

## 🚀 Agent Architecture
* **`Inventory_Agent` (Supply Chain & Stock Specialist):** Monitorea la velocidad de ventas de los SKUs, los colchones de stock de seguridad y calcula los retrasos de producción/envío desde los proveedores de Asia.
* **`Marketing_Agent` (Growth & Ad-Spend Optimizer):** Optimiza el calendario de pautas publicitarias, la asignación de presupuestos semanales y las prioridades de campañas según la tracción comercial.
* **`Operations_Orchestrator` (The Master Brain):** Recibe las crisis operativas, interroga secuencialmente a los agentes especializados, unifica los contextos y ejecuta un mandato ejecutivo de contingencia.

## 🛠️ Tech Stack & AI Concepts
* **Language:** Python 3
* **AI Framework Logic:** Multi-Agent Collaboration, Context Isolation, Role-Based Prompting.
* **Core Business Logic:** Cross-border Logistics, Ad-Spend Efficiency, Inventory Turnover, Retail Risk Management.

## 📊 Sample Execution Log
When a crisis is triggered (e.g., *Upcoming high ad-spend campaign vs. overseas shipping bottleneck*), the multi-agent framework orchestrates the following response layout:

```text
🚀 [Orchestrator] Initiating Multi-Agent Resolution for: 'High ad spend scheduled for next week but warehouse alerts indicate potential supply chain delays.'

[Inventory_Agent] Analyzing operations...
LOGISTICS REPORT:
- High-Waist Leggings 'Seamless Pro' are CRITICALLY LOW (15 units left).
- Lead time from current Asia manufacturer is 25 days.
- Action: Production order must be submitted immediately to avoid a 20-day stockout.
--------------------------------------------------
[Marketing_Agent] Analyzing operations...
MARKETING INSTANCE:
- Next week's Ad Spend ($3,000) is scheduled to push the 'Seamless Pro' Leggings line.
- Risk: If active ads run without stock, conversion rate will drop and ad-spend ROI will be negative.
--------------------------------------------------
[Orchestrator] Claude Intelligence Consolidation:

⚠️ EXECUTIVE DECISION MANDATE FOR BENDITA RETAIL:
1. PAUSE the upcoming 'Seamless Pro Leggings' paid campaigns immediately to protect capital.
2. REALLOCATE the $3,000 ad budget to the 'Oversized Hoodie' collection which has stable inventory (150+ units).
3. EXECUTE emergency reorder to the overseas supplier for 500 units of leggings via air freight to slash lead time.

Status: Crisis averted. Operations and marketing aligned.
