// Dataset information database
const datasets = {
    'BTC-USD': { name: 'Bitcoin', icon: '₿', category: 'Layer 1 Blockchain', consensus: 'Proof of Work', supply: '21M BTC', status: 'Live' },
    'ETH-USD': { name: 'Ethereum', icon: 'Ξ', category: 'Layer 1 Blockchain', consensus: 'Proof of Stake', supply: 'Unlimited', status: 'Live' },
    'BNB-USD': { name: 'Binance Coin', icon: '💰', category: 'Exchange Token', consensus: 'BNB Chain', supply: '200M BNB', status: 'Live' },
    'XRP-USD': { name: 'Ripple', icon: '🌊', category: 'Payment Network', consensus: 'Consensus Protocol', supply: '100B XRP', status: 'Live' },
    'ADA-USD': { name: 'Cardano', icon: '🔷', category: 'Layer 1 Blockchain', consensus: 'Proof of Stake', supply: '45B ADA', status: 'Live' },
    'SOL-USD': { name: 'Solana', icon: '☀️', category: 'Layer 1 Blockchain', consensus: 'Proof of History', supply: 'Unlimited', status: 'Live' },
    'DOGE-USD': { name: 'Dogecoin', icon: '🐕', category: 'Meme Coin', consensus: 'Proof of Work', supply: 'Unlimited', status: 'Live' },
    'DOT-USD': { name: 'Polkadot', icon: '🔴', category: 'Layer 0 Blockchain', consensus: 'Nominated PoS', supply: '1.2B DOT', status: 'Live' },
    'MATIC-USD': { name: 'Polygon', icon: '🟣', category: 'Layer 2 Scaling', consensus: 'Proof of Stake', supply: '10B MATIC', status: 'Live' },
    'AAVE-USD': { name: 'Aave', icon: '💎', category: 'DeFi Protocol', consensus: 'Lending Platform', supply: '16M AAVE', status: 'Available' },
    'UNI-USD': { name: 'Uniswap', icon: '🦄', category: 'DeFi Protocol', consensus: 'DEX Platform', supply: '1B UNI', status: 'Live' },
    'LINK-USD': { name: 'Chainlink', icon: '🔗', category: 'Oracle Network', consensus: 'Decentralized Oracle', supply: '1B LINK', status: 'Live' },
    'ATOM-USD': { name: 'Cosmos', icon: '⚛️', category: 'Layer 0 Blockchain', consensus: 'Tendermint BFT', supply: 'Unlimited', status: 'Live' },
    'LTC-USD': { name: 'Litecoin', icon: '🔵', category: 'Layer 1 Blockchain', consensus: 'Proof of Work', supply: '84M LTC', status: 'Live' },
    'AVAX-USD': { name: 'Avalanche', icon: '❄️', category: 'Layer 1 Blockchain', consensus: 'Avalanche Consensus', supply: '720M AVAX', status: 'Live' },
    'USDT-USD': { name: 'Tether', icon: '💵', category: 'Stablecoin', consensus: 'Fiat-Backed', supply: 'Variable', status: 'Stable' },
    'USDC-USD': { name: 'USD Coin', icon: '💲', category: 'Stablecoin', consensus: 'Fiat-Backed', supply: 'Variable', status: 'Stable' },
    'XLM-USD': { name: 'Stellar', icon: '🌐', category: 'Payment Network', consensus: 'Stellar Consensus', supply: '50B XLM', status: 'Live' },
    'XMR-USD': { name: 'Monero', icon: '🔶', category: 'Privacy Coin', consensus: 'Proof of Work', supply: 'Unlimited', status: 'Live' },
    'EOS-USD': { name: 'EOS', icon: '💠', category: 'Layer 1 Blockchain', consensus: 'Delegated PoS', supply: 'Unlimited', status: 'Live' },
    'TRX-USD': { name: 'Tron', icon: '🎯', category: 'Layer 1 Blockchain', consensus: 'Delegated PoS', supply: 'Unlimited', status: 'Live' },
    'XTZ-USD': { name: 'Tezos', icon: '🟢', category: 'Layer 1 Blockchain', consensus: 'Liquid PoS', supply: 'Unlimited', status: 'Live' },
    'VET-USD': { name: 'VeChain', icon: '🔸', category: 'Supply Chain', consensus: 'PoA 2.0', supply: '86B VET', status: 'Live' },
    'ALGO-USD': { name: 'Algorand', icon: '🌟', category: 'Layer 1 Blockchain', consensus: 'Pure PoS', supply: '10B ALGO', status: 'Live' },
    'ARB-USD': { name: 'Arbitrum', icon: '🔺', category: 'Layer 2 Scaling', consensus: 'Optimistic Rollup', supply: '10B ARB', status: 'Live' },
    'OP-USD': { name: 'Optimism', icon: '🔴', category: 'Layer 2 Scaling', consensus: 'Optimistic Rollup', supply: '4.3B OP', status: 'Live' },
    'PEPE-USD': { name: 'Pepe', icon: '🐸', category: 'Meme Coin', consensus: 'ERC-20 Token', supply: '420T PEPE', status: 'Volatile' },
    'SHIB-USD': { name: 'Shiba Inu', icon: '🐕‍🦺', category: 'Meme Coin', consensus: 'ERC-20 Token', supply: '589T SHIB', status: 'Volatile' },
    'FLOKI-USD': { name: 'Floki Inu', icon: '🌙', category: 'Meme Coin', consensus: 'Multi-Chain', supply: '10T FLOKI', status: 'Volatile' },
    'AXS-USD': { name: 'Axie Infinity', icon: '🎮', category: 'Gaming Token', consensus: 'ERC-20 Token', supply: '270M AXS', status: 'Live' },
    'SAND-USD': { name: 'The Sandbox', icon: '🏝️', category: 'Metaverse Token', consensus: 'ERC-20 Token', supply: '3B SAND', status: 'Live' },
    'MANA-USD': { name: 'Decentraland', icon: '🌍', category: 'Metaverse Token', consensus: 'ERC-20 Token', supply: '2.2B MANA', status: 'Live' },
    'GALA-USD': { name: 'Gala', icon: '🎯', category: 'Gaming Token', consensus: 'ERC-20 Token', supply: '50B GALA', status: 'Live' },
    'ENJ-USD': { name: 'Enjin Coin', icon: '🎲', category: 'Gaming NFT', consensus: 'ERC-20 Token', supply: '1B ENJ', status: 'Live' },
    'FET-USD': { name: 'Fetch.ai', icon: '🤖', category: 'AI Token', consensus: 'Machine Learning', supply: '1.2B FET', status: 'Live' },
    'AGIX-USD': { name: 'SingularityNET', icon: '🧠', category: 'AI Token', consensus: 'AI Marketplace', supply: '2B AGIX', status: 'Live' },
    'OCEAN-USD': { name: 'Ocean Protocol', icon: '🔮', category: 'Data Token', consensus: 'Data Exchange', supply: '1.4B OCEAN', status: 'Live' },
    'GRT-USD': { name: 'The Graph', icon: '📊', category: 'Indexing Protocol', consensus: 'Query Network', supply: '10B GRT', status: 'Live' },
    'ZEC-USD': { name: 'Zcash', icon: '🔐', category: 'Privacy Coin', consensus: 'Proof of Work', supply: '21M ZEC', status: 'Live' },
    'DASH-USD': { name: 'Dash', icon: '🛡️', category: 'Privacy Coin', consensus: 'Proof of Work', supply: '18.9M DASH', status: 'Live' },
    'CRO-USD': { name: 'Crypto.com Coin', icon: '🔷', category: 'Exchange Token', consensus: 'Cronos Chain', supply: '30B CRO', status: 'Live' },
    'FTT-USD': { name: 'FTX Token', icon: '🟦', category: 'Exchange Token', consensus: 'ERC-20 Token', supply: '350M FTT', status: 'Delisted' },
    'OKB-USD': { name: 'OKB', icon: '🔶', category: 'Exchange Token', consensus: 'OKX Chain', supply: '300M OKB', status: 'Live' },
    'CAKE-USD': { name: 'PancakeSwap', icon: '🥞', category: 'DEX Token', consensus: 'BEP-20 Token', supply: 'Unlimited', status: 'Live' },
    'SUSHI-USD': { name: 'SushiSwap', icon: '🌊', category: 'DEX Token', consensus: 'ERC-20 Token', supply: '250M SUSHI', status: 'Live' },
    'CRV-USD': { name: 'Curve DAO', icon: '⚡', category: 'DeFi Protocol', consensus: 'Stablecoin DEX', supply: '3B CRV', status: 'Live' },
    '1INCH-USD': { name: '1inch', icon: '🔄', category: 'DEX Aggregator', consensus: 'ERC-20 Token', supply: '1.5B 1INCH', status: 'Live' },
    'MKR-USD': { name: 'Maker', icon: '💰', category: 'DeFi Protocol', consensus: 'Governance Token', supply: '1M MKR', status: 'Live' },
    'COMP-USD': { name: 'Compound', icon: '🏦', category: 'Lending Protocol', consensus: 'ERC-20 Token', supply: '10M COMP', status: 'Live' },
    'APT-USD': { name: 'Aptos', icon: '🌐', category: 'Layer 1 Blockchain', consensus: 'Proof of Stake', supply: '1B APT', status: 'Live' },
    'SUI-USD': { name: 'Sui', icon: '💎', category: 'Layer 1 Blockchain', consensus: 'Delegated PoS', supply: '10B SUI', status: 'Live' },
    'NEAR-USD': { name: 'Near Protocol', icon: '🔥', category: 'Layer 1 Blockchain', consensus: 'Nightshade Sharding', supply: '1B NEAR', status: 'Live' },
    'HBAR-USD': { name: 'Hedera', icon: '🌟', category: 'Hashgraph', consensus: 'Hashgraph Consensus', supply: '50B HBAR', status: 'Live' },
    'ICP-USD': { name: 'Internet Computer', icon: '🔷', category: 'Layer 1 Blockchain', consensus: 'Chain Key', supply: '469M ICP', status: 'Live' },
    'BAND-USD': { name: 'Band Protocol', icon: '🔗', category: 'Oracle Network', consensus: 'Delegated PoS', supply: '100M BAND', status: 'Live' },
    'FIL-USD': { name: 'Filecoin', icon: '📡', category: 'Storage Network', consensus: 'Proof of Storage', supply: '2B FIL', status: 'Live' },
    'AR-USD': { name: 'Arweave', icon: '💾', category: 'Storage Network', consensus: 'Proof of Access', supply: '66M AR', status: 'Live' },
    'DAI-USD': { name: 'Dai', icon: '💵', category: 'Stablecoin', consensus: 'Crypto-Backed', supply: 'Variable', status: 'Stable' },
    'TUSD-USD': { name: 'TrueUSD', icon: '💲', category: 'Stablecoin', consensus: 'Fiat-Backed', supply: 'Variable', status: 'Stable' },
    'USDP-USD': { name: 'Pax Dollar', icon: '💰', category: 'Stablecoin', consensus: 'Fiat-Backed', supply: 'Variable', status: 'Stable' }
};

// Make currentTicker globally accessible
window.currentTicker = '';
let currentTicker = '';

// Add click handlers to all dataset cards on page load
document.addEventListener('DOMContentLoaded', function() {
    console.log('Datasets.js loaded');
    const cards = document.querySelectorAll('.dataset-card');
    console.log('Found', cards.length, 'dataset cards');
    
    cards.forEach(card => {
        card.addEventListener('click', function() {
            const nameElement = this.querySelector('.dataset-name');
            if (nameElement) {
                const fullText = nameElement.textContent;
                const match = fullText.match(/\(([^)]+)\)/);
                if (match) {
                    const ticker = match[1];
                    const data = datasets[ticker];
                    if (data) {
                        openModal(data.name, ticker, data.icon, data.category, data.consensus, data.supply, data.status);
                    }
                }
            }
        });
    });
});

function openModal(name, ticker, icon, category, consensus, supply, status) {
    currentTicker = ticker;
    window.currentTicker = ticker;
    document.getElementById('modalIcon').textContent = icon;
    document.getElementById('modalTitle').textContent = name;
    document.getElementById('modalTicker').textContent = ticker;
    document.getElementById('modalCategory').textContent = category;
    document.getElementById('modalConsensus').textContent = consensus;
    document.getElementById('modalSupply').textContent = supply;
    document.getElementById('modalStatus').textContent = status;
    document.getElementById('datasetModal').classList.add('active');
    console.log('✅ Modal opened for:', ticker);
}

function closeModal() {
    document.getElementById('datasetModal').classList.remove('active');
}

function useDataset() {
    const dashboardUrl = document.getElementById('dashboardUrl')?.value;
    const ticker = currentTicker || window.currentTicker;
    console.log('🚀 Using dataset:', ticker, 'Dashboard URL:', dashboardUrl);
    
    if (!dashboardUrl) {
        alert('❌ Dashboard URL not found');
        return;
    }
    
    if (ticker) {
        window.location.href = dashboardUrl + '?ticker=' + ticker;
    } else {
        alert('⚠️ Please select a cryptocurrency first');
    }
}

// Close modal on outside click
window.onclick = function(event) {
    const modal = document.getElementById('datasetModal');
    if (event.target == modal) {
        closeModal();
    }
}

// Close modal on ESC key
document.addEventListener('keydown', function(event) {
    if (event.key === 'Escape') {
        closeModal();
    }
});
