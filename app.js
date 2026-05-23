document.addEventListener('DOMContentLoaded', () => {
    // Buttons
    const btnRunAudit = document.getElementById('btn-run-audit');
    const btnExport = document.getElementById('btn-export');
    
    // States
    const stateEmpty = document.getElementById('state-empty');
    const stateLoading = document.getElementById('state-loading');
    const stateResults = document.getElementById('state-results');
    
    // Forms & Inputs
    const auditForm = document.getElementById('audit-form');
    
    // Output Elements
    const gaugeScore = document.getElementById('gauge-score');
    const gaugeCircle = document.getElementById('gauge-circle');
    const verdictBadge = document.getElementById('verdict-badge');
    const verdictCard = document.getElementById('verdict-card');
    const howeyVal = document.getElementById('howey-val');
    const decVal = document.getElementById('dec-val');
    
    const labelHowey = document.getElementById('label-howey');
    const fillHowey = document.getElementById('fill-howey');
    const labelMica = document.getElementById('label-mica');
    const fillMica = document.getElementById('fill-mica');
    const labelDec = document.getElementById('label-decentralization');
    const fillDec = document.getElementById('fill-decentralization');
    
    const renderedReport = document.getElementById('rendered-report');
    const rawReportText = document.getElementById('raw-report-text');
    
    // Tabs
    const tabButtons = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');

    // Templates
    const tplUtility = document.getElementById('tpl-utility');
    const tplDefi = document.getElementById('tpl-defi');
    const tplStable = document.getElementById('tpl-stable');

    // ==========================================================================
    // TEMPLATE QUICK FILL HANDLERS
    // ==========================================================================
    tplUtility.addEventListener('click', () => fillTemplate('utility'));
    tplDefi.addEventListener('click', () => fillTemplate('defi'));
    tplStable.addEventListener('click', () => fillTemplate('stable'));

    function fillTemplate(type) {
        if (type === 'utility') {
            document.getElementById('token-name').value = "Utility Ledger (UTL)";
            document.getElementById('blockchain').value = "Solana";
            document.getElementById('dist-sale').value = "65";
            document.getElementById('dist-team').value = "10";
            document.getElementById('dist-treasury').value = "25";
            document.getElementById('vesting').value = "Founding Team: 1 year cliff, 4 years linear vesting. Core developers: 2 years linear.";
            document.getElementById('staking').value = "No staking yield. Staking is purely required as collateral to host disk storage nodes.";
            document.getElementById('buybacks').value = "No buybacks or profit distribution. Transaction gas fees are burnt automatically.";
            document.getElementById('upgrade-rights').value = "Proxy contracts are deleted. Contract upgrades require independent node operator client updates.";
            document.getElementById('open-source').value = "100% open source under Apache 2.0. Over 800 independent storage nodes validate blocks.";
            document.getElementById('marketing').value = "Marketing centers solely on data security and developer documentation. Whitepaper warns that token acquisition should be for file storage service utilization, with zero expectation of profit.";
        } else if (type === 'defi') {
            document.getElementById('token-name').value = "YieldHarvest (YLD)";
            document.getElementById('blockchain').value = "Ethereum";
            document.getElementById('dist-sale').value = "45";
            document.getElementById('dist-team').value = "30";
            document.getElementById('dist-treasury').value = "25";
            document.getElementById('vesting').value = "Team tokens have a 6-month lockup, then fully unlocked. VCs have no lockup.";
            document.getElementById('staking').value = "Staking offers a fixed 28% APY paid in newly minted YLD tokens.";
            document.getElementById('buybacks').value = "30% of platform swap fee revenues are pooled and redistributed to YLD stakers weekly.";
            document.getElementById('upgrade-rights').value = "Smart contracts upgraded via a 3-of-5 multisig controlled entirely by company co-founders.";
            document.getElementById('open-source').value = "Verified Solidity contracts, but indexer code and web dashboard interface remain closed-source.";
            document.getElementById('marketing').value = "Promo campaigns emphasize: 'Passively grow your wealth. The YLD token turns protocol volume into direct profits. Hold APY loops to yield financial freedom.'";
        } else if (type === 'stable') {
            document.getElementById('token-name').value = "EuroAnchor (EUR-A)";
            document.getElementById('blockchain').value = "Solana";
            document.getElementById('dist-sale').value = "0";
            document.getElementById('dist-team').value = "0";
            document.getElementById('dist-treasury').value = "100";
            document.getElementById('vesting').value = "No vesting. Minted and burnt dynamically based on Euro fiat deposit claims.";
            document.getElementById('staking').value = "0% staking yield. Reserves yield is kept by the issuer to cover operation costs.";
            document.getElementById('buybacks').value = "No buybacks or secondary market operations by the issuer.";
            document.getElementById('upgrade-rights').value = "Admin key holds blacklist privileges, held in institutional custody.";
            document.getElementById('open-source').value = "Smart contracts are open source. Reserve assets are audited monthly by independent accounts.";
            document.getElementById('marketing').value = "EUR-A is marketed as a stable settlement unit. Every token guarantees a 1:1 redeemable claim for Euros held in reserves at EU regulated banking entities.";
        }
    }

    // ==========================================================================
    // TABS
    // ==========================================================================
    tabButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            tabButtons.forEach(b => b.classList.remove('active'));
            tabContents.forEach(c => c.classList.remove('active'));
            
            btn.classList.add('active');
            const tabId = `tab-${btn.dataset.tab}`;
            document.getElementById(tabId).classList.add('active');
        });
    });

    // ==========================================================================
    // AUDIT LOGIC & BACKEND CONNECTION
    // ==========================================================================
    auditForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        // Show Loading State
        stateEmpty.classList.add('hidden');
        stateResults.classList.add('hidden');
        stateLoading.classList.remove('hidden');

        // Extract Form Inputs
        const tokenName = document.getElementById('token-name').value;
        const blockchain = document.getElementById('blockchain').value;
        const distSale = document.getElementById('dist-sale').value;
        const distTeam = document.getElementById('dist-team').value;
        const distTreasury = document.getElementById('dist-treasury').value;
        const vesting = document.getElementById('vesting').value;
        const staking = document.getElementById('staking').value;
        const buybacks = document.getElementById('buybacks').value;
        const upgradeRights = document.getElementById('upgrade-rights').value;
        const openSource = document.getElementById('open-source').value;
        const marketing = document.getElementById('marketing').value;

        // Construct User Input
        const userInput = `Token: ${tokenName}
Blockchain: ${blockchain}
Token Distribution:
  - Public Sale / Pre-sale: ${distSale}%
  - Founding Team / Advisors: ${distTeam}% (Vesting: ${vesting})
  - Treasury / Ecosystem: ${distTreasury}%
Token Utility & Economics:
  - Staking: ${staking}
  - Buybacks / Burns: ${buybacks}
Governance Setup:
  - Upgrade rights: ${upgradeRights}
  - Client open-source: ${openSource}
Project Marketing / Value Pitch:
  - "${marketing}"`;

        try {
            // Initiate loader sequence (visual effect)
            const animationPromise = runLoaderAnimation();
            
            // Determine target host: if loaded via file:// protocol, call localhost:3000
            const apiHost = (window.location.protocol === 'file:' || window.location.origin === 'null') 
                ? 'http://localhost:3000' 
                : '';

            // Initiate backend request simultaneously
            const fetchPromise = fetch(`${apiHost}/api/audit`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ input: userInput })
            }).then(async res => {
                const data = await res.json();
                if (!res.ok) {
                    throw new Error(data.error || 'Server error occurred during audit.');
                }
                return data.report;
            });

            // Wait for both the loader animation and the network request to finish
            const [_, reportText] = await Promise.all([animationPromise, fetchPromise]);

            displayResults(reportText);
        } catch (error) {
            console.error(error);
            alert(`Audit failed: ${error.message}`);
            stateLoading.classList.add('hidden');
            stateEmpty.classList.remove('hidden');
        }
    });

    function delay(ms) {
        return new Promise(resolve => setTimeout(resolve, ms));
    }

    async function runLoaderAnimation() {
        const steps = [
            { id: 'step-0', title: 'Data Received', desc: 'Parsing token distribution and governance parameters...' },
            { id: 'step-1', title: 'SEC Howey Test', desc: 'Simulating investment criteria and efforts of others...' },
            { id: 'step-2', title: 'MiCA Compliance', desc: 'Checking token taxonomy, ART/EMT guidelines, and reserve rights...' },
            { id: 'step-3', title: 'Decentralization Metrics', desc: 'Calculating Nakamoto coefficient and upgrade centralization risks...' },
            { id: 'step-4', title: 'Verdict Compilation', desc: 'Drafting composite scorecard and actionable remediation plans...' }
        ];

        const progressBar = document.getElementById('audit-progress');
        const loaderTitle = document.getElementById('loader-title');
        const loaderDesc = document.getElementById('loader-description');

        // Reset steps
        steps.forEach(s => {
            const el = document.getElementById(s.id);
            el.className = 'loader-step';
            el.querySelector('i').className = 'fa-regular fa-circle';
        });

        for (let i = 0; i < steps.length; i++) {
            const currentStep = steps[i];
            const el = document.getElementById(currentStep.id);
            
            el.className = 'loader-step active';
            el.querySelector('i').className = 'fa-solid fa-circle-notch fa-spin';
            
            loaderTitle.textContent = currentStep.title;
            loaderDesc.textContent = currentStep.desc;
            
            progressBar.style.width = `${(i + 1) * 20}%`;
            
            await delay(1000); // 1s per visual step
            
            el.className = 'loader-step completed';
            el.querySelector('i').className = 'fa-solid fa-circle-check';
        }
    }

    // ==========================================================================
    // PARSING & RENDERING
    // ==========================================================================
    function displayResults(markdownText) {
        // Raw text copy
        rawReportText.value = markdownText;

        // Parse key elements
        const scores = parseScores(markdownText);
        
        // Update Composite Score Gauge
        gaugeScore.textContent = scores.composite;
        // SVG circle stroke offset: Circumference is 2 * pi * 40 = 251.2
        const offset = 251.2 - (251.2 * scores.composite) / 100;
        gaugeCircle.style.strokeDashoffset = offset;

        // Update Verdict Card colors
        verdictBadge.textContent = scores.verdictText;
        verdictCard.className = 'rating-widget'; // reset
        
        if (scores.verdictText.includes('LOW')) {
            verdictCard.classList.add('rating-low');
            gaugeCircle.style.stroke = 'var(--success)';
        } else if (scores.verdictText.includes('MEDIUM')) {
            verdictCard.classList.add('rating-medium');
            gaugeCircle.style.stroke = 'var(--warning)';
        } else {
            verdictCard.classList.add('rating-high');
            gaugeCircle.style.stroke = 'var(--danger)';
        }

        // Section Breakdown values
        howeyVal.textContent = `${scores.howey}/100`;
        decVal.textContent = `${scores.dec}/10`;

        // Howey Meter fill
        labelHowey.textContent = `Howey Security Risk: ${scores.howey}/100`;
        fillHowey.style.width = `${scores.howey}%`;
        fillHowey.className = 'meter-fill ' + (scores.howey > 65 ? 'bg-red' : scores.howey > 35 ? 'bg-yellow' : 'bg-green');

        // MiCA Meter
        labelMica.textContent = `MiCA Risk: ${scores.micaLevel}`;
        fillMica.className = 'meter-fill';
        if (scores.micaLevel.includes('Non-Compliant') || scores.micaLevel.includes('High')) {
            fillMica.style.width = '90%';
            fillMica.classList.add('bg-red');
        } else if (scores.micaLevel.includes('Medium')) {
            fillMica.style.width = '60%';
            fillMica.classList.add('bg-yellow');
        } else {
            fillMica.style.width = '30%';
            fillMica.classList.add('bg-green');
        }

        // Decentralization Meter
        labelDec.textContent = `Decentralization: ${scores.dec}/10`;
        fillDec.style.width = `${scores.dec * 10}%`;
        fillDec.className = 'meter-fill ' + (scores.dec > 7 ? 'bg-green' : scores.dec > 4 ? 'bg-yellow' : 'bg-red');

        // Render Markdown into HTML
        renderedReport.innerHTML = renderMarkdown(markdownText);

        // Transition States
        stateLoading.classList.add('hidden');
        stateResults.classList.remove('hidden');
    }

    // Extract stats with Regular Expressions
    function parseScores(md) {
        // Defaults
        let howey = 50;
        let dec = 5;
        let micaLevel = 'Medium';
        let verdictText = 'MEDIUM RISK';
        let composite = 50;

        // Howey score regex: e.g. "Howey Score: 45/100" or "**Howey Score: 45/100**"
        const howeyMatch = md.match(/Howey Score:\s*\*?(\d+)\*?\/100/i);
        if (howeyMatch) howey = parseInt(howeyMatch[1]);

        // Decentralization score: e.g. "Decentralization Score: 8/10"
        const decMatch = md.match(/Decentralization Score:\s*\*?(\d+)\*?\/10/i);
        if (decMatch) dec = parseInt(decMatch[1]);

        // MiCA classification: e.g. "MiCA Risk Level: [Low]" or "**MiCA Risk Level:** Medium"
        const micaMatch = md.match(/MiCA Risk Level:\s*\*?\[?(Low|Medium|High|Non-Compliant)\]?\*?/i);
        if (micaMatch) micaLevel = micaMatch[1];

        // Verdict: e.g. "Regulatory Risk Verdict: [🟢 LOW RISK]"
        const verdictMatch = md.match(/Regulatory Risk Verdict:\s*\*?\[?.*(LOW RISK|MEDIUM RISK|HIGH RISK)\]?\*?/i);
        if (verdictMatch) {
            verdictText = verdictMatch[1];
        } else {
            // Backup check
            if (howey > 65 || dec < 4) verdictText = 'HIGH RISK';
            else if (howey < 35 && dec > 7) verdictText = 'LOW RISK';
        }

        // Composite Compliance Score: e.g. "Composite Compliance Score: [85]/100"
        const compositeMatch = md.match(/Composite Compliance Score:\s*\*?\[?(\d+)\]?\/100/i);
        if (compositeMatch) composite = parseInt(compositeMatch[1]);

        return { howey, dec, micaLevel, verdictText, composite };
    }

    // Markdown Parser
    function renderMarkdown(md) {
        let html = md;

        // Replace headers
        html = html.replace(/^### (.*$)/gim, '<h3>$1</h3>');
        html = html.replace(/^## (.*$)/gim, '<h2>$1</h2>');
        html = html.replace(/^# (.*$)/gim, '<h1>$1</h1>');

        // Replace bold
        html = html.replace(/\*\*(.*?)\*\*/gim, '<strong>$1</strong>');

        // Replace bullet points (multiline replace)
        html = html.replace(/^\s*-\s+(.*$)/gim, '<li>$1</li>');
        html = html.replace(/^\s*\*\s+(.*$)/gim, '<li>$1</li>');
        
        // Wrap lists
        html = html.replace(/(<li>.*<\/li>)/gms, '<ul>$1<\/ul>');

        // Replace blockquotes
        html = html.replace(/^\>\s+(.*$)/gim, '<blockquote>$1</blockquote>');

        // Replace code
        html = html.replace(/`(.*?)`/gim, '<code>$1</code>');

        // Replace horizontal rules
        html = html.replace(/^---/gim, '<hr>');

        // Handle paragraphs (double line breaks)
        html = html.replace(/\n\n/gim, '<br><br>');

        return html;
    }

    // Export file
    btnExport.addEventListener('click', () => {
        const text = rawReportText.value;
        const blob = new Blob([text], { type: 'text/markdown' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        
        const tokenNameClean = document.getElementById('token-name').value.replace(/[^a-z0-9]/gi, '_').toLowerCase();
        
        a.href = url;
        a.download = `compliance_audit_${tokenNameClean}.md`;
        a.click();
        
        URL.revokeObjectURL(url);
    });
});
