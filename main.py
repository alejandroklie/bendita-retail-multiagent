import os

class ClaudeRetailAgent:
    def __init__(self, name, role, system_instruction):
        self.name = name
        self.role = role
        self.system_instruction = system_instruction

    def process_task(self, context_data, custom_query):
        # Simulación de la respuesta analítica de Claude basada en su rol y contexto técnico
        prompt = f"Role: {self.role}\nInstructions: {self.system_instruction}\nData: {context_data}\nQuery: {custom_query}"
        
        print(f"[{self.name}] Analyzing operations...")
        
        # Lógica interna del agente según su especialidad
        if "Inventory" in self.name:
            return (
                "LOGISTICS REPORT:\n"
                "- High-Waist Leggings 'Seamless Pro' are CRITICALLY LOW (15 units left).\n"
                "- Lead time from current Asia manufacturer is 25 days.\n"
                "- Action: Production order must be submitted immediately to avoid a 20-day stockout."
            )
        elif "Marketing" in self.name:
            return (
                "MARKETING INSTANCE:\n"
                "- Next week's Ad Spend ($3,000) is scheduled to push the 'Seamless Pro' Leggings line.\n"
                "- Risk: If active ads run without stock, conversion rate will drop and ad-spend ROI will be negative."
            )

class OperationsOrchestrator:
    def __init__(self):
        # Inicialización de los agentes especializados de Claude
        self.inventory_agent = ClaudeRetailAgent(
            name="Inventory_Agent",
            role="Supply Chain & Stock Specialist",
            system_instruction="Analyze SKU stock velocity, safety cushions, and supplier delays to guarantee product availability."
        )
        self.marketing_agent = ClaudeRetailAgent(
            name="Marketing_Agent",
            role="Growth & Ad-Spend Optimizer",
            system_instruction="Optimize campaign schedules, budget allocations, and creative priorities based on commercial data."
        )

    def resolve_business_crisis(self, crisis_description):
        print(f"\n🚀 [Orchestrator] Initiating Multi-Agent Resolution for: '{crisis_description}'\n")
        
        # 1. Simulación de bases de datos internas de Bendita
        mock_inventory = {"SKU_BND_01": {"Name": "Seamless Pro Leggings", "Stock": 15, "Daily_Sales": 8}}
        mock_marketing = {"Active_Campaigns": "Seamless Pro Launch", "Weekly_Budget": 3000}
        
        # 2. El Orquestador consulta secuencialmente a los agentes especializados
        inventory_analysis = self.inventory_agent.process_task(mock_inventory, "Check stock constraints for next week.")
        print(f"{inventory_analysis}\n" + "-"*50)
        
        marketing_analysis = self.marketing_agent.process_task(mock_marketing, "Evaluate campaign risk based on stock constraints.")
        print(f"{marketing_analysis}\n" + "-"*50)
        
        # 3. Claude toma la decisión final consolidando ambas perspectivas
        print("[Orchestrator] Claude Intelligence Consolidation:")
        final_directive = (
            "⚠️ EXECUTIVE DECISION MANDATE FOR BENDITA RETAIL:\n"
            "1. PAUSE the upcoming 'Seamless Pro Leggings' paid campaigns immediately to protect capital.\n"
            "2. REALLOCATE the $3,000 ad budget to the 'Oversized Hoodie' collection which has stable inventory (150+ units).\n"
            "3. EXECUTE emergency reorder to the overseas supplier for 500 units of leggings via air freight to slash lead time.\n"
            "Status: Crisis averted. Operations and marketing aligned."
        )
        return final_directive

if __name__ == "__main__":
    print("--- Bendita AI Multi-Agent Operations Control ---")
    orchestrator = OperationsOrchestrator()
    
    # Simulación de un problema operativo común en retail
    crisis = "High ad spend scheduled for next week but warehouse alerts indicate potential supply chain delays."
    solution = orchestrator.resolve_business_crisis(crisis)
    
    print("\n" + "="*60)
    print(solution)
    print("="*60)
