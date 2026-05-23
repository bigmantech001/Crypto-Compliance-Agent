# ⚖️ Crypto Regulatory Compliance & MiCA Audit Officer

This folder contains the master prompt for the **Crypto Regulatory Compliance & MiCA Audit Officer**, designed to evaluate any token project's regulatory posture across the US SEC's Howey Test, European Union's MiCA, and general decentralization metrics.

---

## 🚀 How to Launch on Swarms Marketplace

To publish this agent on the Swarms Marketplace:
1. Go to [swarms.world/launch](https://swarms.world/launch)
2. Select **Prompt** as the launch type
3. Use the following fields from [prompt_submission.py](file:///c:/Users/IFEANYICHUKWU/OneDrive/Desktop/crypto_compliance_agent/prompt_submission.py):
   - **Name**: `Crypto Regulatory Compliance & MiCA Audit Officer`
   - **Tags**: `defi, finance, legal, regulatory, compliance, mica, sec, howey-test, risk-management, tokenomics, governance`
   - **Description**: Copy-paste the `DESCRIPTION` from `prompt_submission.py`.
   - **Prompt**: Copy-paste the entire `PROMPT` string from `prompt_submission.py`.

---

## 🛠️ How to Integrate into a Multi-Agent System (Python)

If you want to add this agent to your Python codebase using the `swarms` SDK, you can define it like this:

```python
from swarms import Agent

compliance_officer = Agent(
    agent_name="Compliance-Officer",
    agent_description="Legal and compliance auditor analyzing Howey Test risk, MiCA alignment, and decentralization",
    system_prompt="""[PASTE THE PROMPT CONTENT HERE]""",
    model_name="gpt-4o-mini",
    max_loops=1,
    temperature=0.2, # Lower temperature for more analytical/legal consistency
    max_tokens=4096,
    verbose=True
)

# Run the audit
report = compliance_officer.run("Audit request for [TOKEN NAME] with token distribution: [DETAILS]")
```

---

## 📋 Input Template for Auditing a Project

When querying this agent (manually or programmatically), supply it with details structured like this to get the most accurate legal/regulatory risk audit:

```
Token: [Name & Symbol]
Blockchain: [e.g. Solana, Ethereum]
Token Distribution:
  - Public Sale / Pre-sale: [X]%
  - Founding Team / Advisors: [X]% (Vesting: [e.g. 2 years cliff, 4 years linear])
  - Treasury / Ecosystem: [X]%
Token Utility & Economics:
  - Staking: [e.g. 8% APY from token inflation / protocol fee distribution]
  - Buybacks / Burns: [Yes/No]
  - Governance rights: [e.g. proposing changes, voting on fees, upgrades]
Project Marketing / Value Pitch:
  - [e.g. "We focus on building the best yield loops and sharing 50% of the platform fees back with holders. The team works full-time to maximize utility."]
Founding Setup:
  - Upgrade rights: [e.g. controlled by founding team multi-sig / DAO voting]
  - Client open-source: [Yes/No]
```
