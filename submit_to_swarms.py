import os
import sys
import json
from dotenv import load_dotenv
from prompt_submission import NAME, TAGS, CATEGORY, DESCRIPTION, USE_CASES, PROMPT

# Load environment variables
load_dotenv()

SWARMS_API_URL = "https://swarms.world/api/add-prompt"

def verify_credentials():
    swarms_api_key = os.environ.get("SWARMS_API_KEY")
    creator_wallet = os.environ.get("SOLANA_CREATOR_WALLET")
    private_key = os.environ.get("SOLANA_PRIVATE_KEY")
    
    missing = []
    if not swarms_api_key:
        missing.append("SWARMS_API_KEY")
    if not creator_wallet:
        missing.append("SOLANA_CREATOR_WALLET")
    if not private_key:
        missing.append("SOLANA_PRIVATE_KEY")
        
    if missing:
        print("❌ Error: Missing required environment variables in '.env':")
        for m in missing:
            print(f"   - {m}")
        print("\nPlease create a '.env' file in this directory and populate it:")
        print("SWARMS_API_KEY=your_swarms_platform_api_key")
        print("SOLANA_CREATOR_WALLET=your_solana_wallet_address")
        print("SOLANA_PRIVATE_KEY=your_solana_wallet_private_key")
        print("\nNote: Tokenization on the Swarms marketplace requires a valid Solana address and key to deploy the bonding curve token ($CCA).")
        sys.exit(1)
        
    return swarms_api_key, creator_wallet, private_key

def main():
    print("🚀 Preparing Swarms Marketplace Submission for:")
    print(f"   Name:        {NAME}")
    print(f"   Ticker:      $CCA")
    print(f"   Description: {DESCRIPTION[:80]}...")
    print(f"   Category:    {CATEGORY}")
    print(f"   Tags:        {TAGS}")
    print(f"   Use Cases:   {len(USE_CASES)} loaded")
    print("--------------------------------------------------")

    # Verify we have everything
    api_key, wallet, private_key = verify_credentials()

    # Split tags into list
    tag_list = [tag.strip() for tag in TAGS.split(",")]

    # Build the submission payload matching Swarms World Schema
    payload = {
        "name": NAME,
        "description": DESCRIPTION,
        "prompt": PROMPT,
        "category": CATEGORY,
        "tags": tag_list,
        "use_cases": USE_CASES,
        # Tokenization & Frenzy Mode
        "tokenized_on": True,
        "ticker": "CCA",
        "creator_wallet": wallet,
        "private_key": private_key
    }

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }

    print(f"📤 Uploading prompt to Swarms marketplace and deploying $CCA token bonding curve...")
    
    # Dynamically import requests
    try:
        import requests
    except ImportError:
        print("❌ Error: The 'requests' library is not installed. Run: pip install requests")
        sys.exit(1)

    try:
        response = requests.post(SWARMS_API_URL, headers=headers, json=payload, timeout=30)
        
        if response.status_code == 200 or response.status_code == 201:
            data = response.json()
            print("\n🎉 SUCCESS! Prompt listed successfully.")
            print(f"🔗 Marketplace Listing URL: {data.get('url', 'https://swarms.world/marketplace')}")
            print(f"🪙 Token Mint Address:      {data.get('mint_address', 'Not returned by API')}")
            print(f"📊 Bonding Curve Status:    {data.get('status', 'Active')}")
        else:
            print(f"\n❌ Marketplace Submission failed with Status {response.status_code}:")
            try:
                print(response.json())
            except Exception:
                print(response.text)
                
    except Exception as e:
        print(f"\n❌ Network error while calling Swarms Marketplace: {e}")

if __name__ == "__main__":
    main()
