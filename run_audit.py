import os
import argparse
import sys
from dotenv import load_dotenv
from prompt_submission import PROMPT, NAME, DESCRIPTION

# Load environment variables from a .env file if it exists
load_dotenv()

def check_env():
    if not os.environ.get("OPENAI_API_KEY"):
        print("⚠️  Warning: OPENAI_API_KEY is not set in your environment variables.")
        print("Please create a '.env' file in this directory with:")
        print("OPENAI_API_KEY=your_api_key_here\n")

def run_agent_audit(audit_input, model_name="gpt-4o-mini"):
    # Dynamically import Swarms. This avoids import errors if swarms isn't installed.
    try:
        from swarms import Agent
    except ImportError:
        print("❌ Error: The 'swarms' framework is not installed.")
        print("Please install it using: pip install swarms python-dotenv")
        sys.exit(1)

    print("🤖 Initializing Swarms Compliance Agent...")
    compliance_officer = Agent(
        agent_name=NAME,
        agent_description=DESCRIPTION,
        system_prompt=PROMPT,
        model_name=model_name,
        max_loops=1,
        temperature=0.2,  # Lower temperature for deterministic legal audits
        max_tokens=4096,
        verbose=True
    )

    print("🔎 Starting regulatory audit. This may take a moment...")
    try:
        report = compliance_officer.run(audit_input)
        return report
    except Exception as e:
        print(f"❌ Error during agent execution: {e}")
        sys.exit(1)

def main():
    check_env()
    
    parser = argparse.ArgumentParser(description="Run the Crypto Regulatory Compliance & MiCA Audit Officer locally.")
    parser.add_argument("--token", type=str, help="Token Name and Symbol (e.g. 'Apex Protocol (APX)')")
    parser.add_argument("--blockchain", type=str, help="Blockchain Network (e.g. 'Solana', 'Ethereum')")
    parser.add_argument("--public-sale", type=str, default="50", help="Public Sale/Pre-sale distribution percentage")
    parser.add_argument("--team-share", type=str, default="20", help="Founding Team/Advisors distribution percentage")
    parser.add_argument("--treasury", type=str, default="30", help="Treasury/Ecosystem distribution percentage")
    parser.add_argument("--vesting", type=str, help="Vesting schedules")
    parser.add_argument("--staking", type=str, help="Staking mechanics and yield details")
    parser.add_argument("--buybacks", type=str, help="Buyback/burn/revenue-sharing policies")
    parser.add_argument("--upgrades", type=str, help="Smart contract upgrade control mechanics")
    parser.add_argument("--nodes", type=str, help="Client node distribution / decentralization details")
    parser.add_argument("--marketing", type=str, help="Marketing focus or public pitch claims")
    parser.add_argument("--model", type=str, default="gpt-4o-mini", help="OpenAI Model name (default: gpt-4o-mini)")
    parser.add_argument("--output", type=str, default="audit_report.md", help="Filename to save the markdown report (default: audit_report.md)")
    
    args = parser.parse_args()

    # If no parameters are provided via command line, use an interactive prompt or fill a template
    if not args.token or not args.blockchain:
        print("💡 No arguments provided. Running a demo audit for 'YieldHarvest (YLD)' on Ethereum...")
        
        # Pre-filled demo parameters
        token_name = "YieldHarvest (YLD)"
        blockchain = "Ethereum"
        public_sale = "55"
        team_share = "25"
        treasury = "20"
        vesting = "Team tokens locked for 6 months. Pre-sale is fully liquid."
        staking = "Staking yield is 28% APY funded through protocol fee allocation."
        buybacks = "50% of AMM transaction fees are distributed to stakers."
        upgrades = "Admin key is a 3-of-5 multi-sig controlled entirely by founders."
        nodes = "Contracts are verified on Etherscan, but client dashboard is closed source."
        marketing = "Buy YLD now to earn passive income. Hold APY loops to yield financial freedom. Team is actively building updates."
    else:
        token_name = args.token
        blockchain = args.blockchain
        public_sale = args.public_sale
        team_share = args.team_share
        treasury = args.treasury
        vesting = args.vesting or "Not Specified"
        staking = args.staking or "No Staking"
        buybacks = args.buybacks or "No Buybacks"
        upgrades = args.upgrades or "Admin keys controlled by core team"
        nodes = args.nodes or "Not Specified"
        marketing = args.marketing or "Not Specified"

    # Construct the query input structure
    audit_input = f"""Token: {token_name}
Blockchain: {blockchain}
Token Distribution:
  - Public Sale / Pre-sale: {public_sale}%
  - Founding Team / Advisors: {team_share}% (Vesting: {vesting})
  - Treasury / Ecosystem: {treasury}%
Token Utility & Economics:
  - Staking: {staking}
  - Buybacks / Burns: {buybacks}
Governance Setup:
  - Upgrade rights: {upgrades}
  - Client open-source: {nodes}
Project Marketing / Value Pitch:
  - "{marketing}"
"""

    print(f"\n==========================================")
    print(f"Token Audit Request Details:")
    print(f"==========================================")
    print(audit_input.strip())
    print(f"==========================================\n")

    # Run the audit agent
    report = run_agent_audit(audit_input, model_name=args.model)

    # Save to file
    try:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(report)
        print(f"✅ Success! Audit report generated and saved to: {args.output}\n")
    except Exception as e:
        print(f"⚠️  Could not write report to file: {e}")

    # Display report preview
    print("--- REPORT PREVIEW ---")
    print(report)
    print("----------------------")

if __name__ == "__main__":
    main()
