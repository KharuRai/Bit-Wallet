// Bitcoin Wallet Demo - Frontend JavaScript

let currentWallet = null;
let privateKeyVisible = false;

// DOM Elements
const createWalletBtn = document.getElementById('createWalletBtn');
const explainBtn = document.getElementById('explainBtn');
const walletSection = document.getElementById('walletSection');
const explanationSection = document.getElementById('explanationSection');
const loading = document.getElementById('loading');
const message = document.getElementById('message');

// Event Listeners
createWalletBtn.addEventListener('click', createWallet);
explainBtn.addEventListener('click', showExplanation);

// Create a new wallet
async function createWallet() {
    try {
        showLoading(true);
        hideMessage();
        
        const response = await fetch('/api/create-wallet', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        const data = await response.json();
        
        if (data.success) {
            currentWallet = data.wallet;
            displayWallet(data.wallet);
            showMessage('Wallet created successfully!', 'success');
        } else {
            showMessage('Error: ' + data.error, 'error');
        }
    } catch (error) {
        showMessage('Error creating wallet: ' + error.message, 'error');
    } finally {
        showLoading(false);
    }
}

// Display wallet information
function displayWallet(wallet) {
    document.getElementById('addressText').textContent = wallet.address;
    document.getElementById('publicKeyText').textContent = wallet.public_key_hex;
    document.getElementById('privateKeyText').textContent = wallet.private_key_hex;
    
    // Reset private key visibility
    privateKeyVisible = false;
    const privateKeyElement = document.getElementById('walletPrivateKey');
    privateKeyElement.classList.remove('visible');
    
    walletSection.classList.remove('hidden');
    document.getElementById('transactionsSection').classList.remove('hidden');
    document.getElementById('memoSection').classList.remove('hidden');
    document.getElementById('faucetSection').classList.remove('hidden');
    
    // Load balance and transactions
    refreshBalance();
    loadTransactions();
    loadMemo();
    
    // Scroll to wallet section
    walletSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Toggle private key visibility
function togglePrivateKey() {
    privateKeyVisible = !privateKeyVisible;
    const privateKeyElement = document.getElementById('walletPrivateKey');
    const toggleBtn = document.getElementById('togglePrivateKey');
    
    if (privateKeyVisible) {
        privateKeyElement.classList.add('visible');
        toggleBtn.textContent = '🙈';
        toggleBtn.title = 'Hide private key';
    } else {
        privateKeyElement.classList.remove('visible');
        toggleBtn.textContent = '👁️';
        toggleBtn.title = 'Show private key';
    }
}

// Copy to clipboard
async function copyToClipboard(elementId, type) {
    try {
        const element = document.getElementById(elementId);
        const text = element.textContent;
        
        await navigator.clipboard.writeText(text);
        
        // Show temporary feedback
        const originalText = element.textContent;
        element.textContent = 'Copied!';
        element.style.color = '#00d084';
        
        setTimeout(() => {
            element.textContent = originalText;
            element.style.color = '';
        }, 2000);
        
        showMessage(`${type.charAt(0).toUpperCase() + type.slice(1)} copied to clipboard!`, 'success');
    } catch (error) {
        showMessage('Failed to copy to clipboard', 'error');
    }
}

// Show process explanation
async function showExplanation() {
    if (!explanationSection.classList.contains('hidden')) {
        explanationSection.classList.add('hidden');
        explainBtn.innerHTML = '<span class="btn-icon">📚</span> Show Process Explanation';
        return;
    }
    
    try {
        showLoading(true);
        
        const response = await fetch('/api/explain-process');
        const data = await response.json();
        
        if (data.success) {
            displaySteps(data.steps);
            explanationSection.classList.remove('hidden');
            explainBtn.innerHTML = '<span class="btn-icon">📚</span> Hide Process Explanation';
        } else {
            showMessage('Error loading explanation', 'error');
        }
    } catch (error) {
        showMessage('Error: ' + error.message, 'error');
    } finally {
        showLoading(false);
    }
}

// Display steps
function displaySteps(steps) {
    const container = document.getElementById('stepsContainer');
    container.innerHTML = '';
    
    steps.forEach(step => {
        const stepElement = document.createElement('div');
        stepElement.className = 'step';
        stepElement.innerHTML = `
            <div style="display: flex; align-items: flex-start;">
                <span class="step-number">${step.step}</span>
                <div style="flex: 1;">
                    <div class="step-title">${step.title}</div>
                    <div class="step-description">${step.description}</div>
                    <div class="step-details">${step.details}</div>
                </div>
            </div>
        `;
        container.appendChild(stepElement);
    });
}

// Show/hide loading
function showLoading(show) {
    if (show) {
        loading.classList.remove('hidden');
    } else {
        loading.classList.add('hidden');
    }
}

// Show message
function showMessage(text, type) {
    message.textContent = text;
    message.className = `message ${type}`;
    message.classList.remove('hidden');
    
    // Auto-hide after 5 seconds
    setTimeout(() => {
        hideMessage();
    }, 5000);
}

// Hide message
function hideMessage() {
    message.classList.add('hidden');
}

// Refresh balance
async function refreshBalance() {
    if (!currentWallet || !currentWallet.address) return;
    
    try {
        const response = await fetch(`/api/balance?address=${currentWallet.address}`);
        const data = await response.json();
        
        if (data.success) {
            const balance = data.balance;
            const balanceText = document.getElementById('balanceText');
            const balanceSats = document.getElementById('balanceSats');
            
            balanceText.textContent = `${balance.toFixed(8)} BTC`;
            balanceSats.textContent = `(${data.balance_sats.toLocaleString()} sats)`;
            
            // Update wallet object
            if (currentWallet) {
                currentWallet.balance = balance;
            }
        }
    } catch (error) {
        console.error('Error refreshing balance:', error);
    }
}

// Load transactions
async function loadTransactions() {
    if (!currentWallet || !currentWallet.address) return;
    
    try {
        const container = document.getElementById('transactionsContainer');
        container.innerHTML = '<p class="loading-text">Loading transactions...</p>';
        
        const response = await fetch(`/api/transactions?address=${currentWallet.address}`);
        const data = await response.json();
        
        if (data.success) {
            displayTransactions(data.transactions);
        } else {
            container.innerHTML = `<p class="error-text">Error: ${data.error}</p>`;
        }
    } catch (error) {
        document.getElementById('transactionsContainer').innerHTML = 
            `<p class="error-text">Error loading transactions: ${error.message}</p>`;
    }
}

// Display transactions
function displayTransactions(transactions) {
    const container = document.getElementById('transactionsContainer');
    
    if (transactions.length === 0) {
        container.innerHTML = '<p class="no-data">No transactions found. Get some testnet Bitcoin from a faucet!</p>';
        return;
    }
    
    let html = '<div class="transactions-list">';
    
    transactions.forEach(tx => {
        const date = new Date(tx.timestamp * 1000).toLocaleString();
        const type = tx.type || 'unknown';
        const status = tx.status || 'pending';
        const value = tx.value || 0;
        const memo = tx.memo || '';
        
        html += `
            <div class="transaction-item ${type}">
                <div class="tx-header">
                    <span class="tx-type ${type}">${type === 'received' ? '📥 Received' : '📤 Sent'}</span>
                    <span class="tx-status ${status}">${status}</span>
                </div>
                <div class="tx-details">
                    <div class="tx-amount">${value.toFixed(8)} BTC</div>
                    <div class="tx-date">${date}</div>
                    <div class="tx-hash">
                        <a href="https://blockstream.info/testnet/tx/${tx.txid}" target="_blank" class="tx-link">
                            ${tx.txid.substring(0, 16)}...
                        </a>
                    </div>
                    ${memo ? `<div class="tx-memo">📝 ${memo}</div>` : ''}
                </div>
            </div>
        `;
    });
    
    html += '</div>';
    container.innerHTML = html;
}

// Refresh transactions
function refreshTransactions() {
    loadTransactions();
}

// Load memo
async function loadMemo() {
    if (!currentWallet || !currentWallet.address) return;
    
    try {
        const response = await fetch(`/api/memo?address=${currentWallet.address}`);
        const data = await response.json();
        
        if (data.success) {
            document.getElementById('memoInput').value = data.memo || '';
        }
    } catch (error) {
        console.error('Error loading memo:', error);
    }
}

// Save memo
async function saveMemo() {
    if (!currentWallet || !currentWallet.address) return;
    
    try {
        const memo = document.getElementById('memoInput').value;
        
        const response = await fetch('/api/memo', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                address: currentWallet.address,
                memo: memo
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showMessage('Memo saved successfully!', 'success');
            // Refresh transactions to show updated memos
            loadTransactions();
        } else {
            showMessage('Error saving memo: ' + data.error, 'error');
        }
    } catch (error) {
        showMessage('Error saving memo: ' + error.message, 'error');
    }
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    console.log('Bitcoin Wallet Demo - Web Interface Loaded');
    console.log('⚠️  This is for EDUCATIONAL PURPOSES ONLY');
    console.log('⚠️  Uses TESTNET only - NOT for real Bitcoin');
});

