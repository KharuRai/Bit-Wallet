# How to Get Testnet Sats (Satoshis)

## 🎯 Quick Answer

**Sats are stored on the blockchain, not on your computer!** Your wallet just reads your balance from the Bitcoin testnet network.

## 📍 How It Works

1. **Your wallet generates an address** (like `mzBc4XxS5p8iYjKkLmNnOoPpQqRrSsTtUuVv`)
2. **Someone sends testnet Bitcoin to that address** (stored on blockchain)
3. **Your wallet checks the blockchain** to see your balance
4. **Balance appears in your wallet** - the sats are on the network, not your device!

## 💰 How to Get Testnet Sats

### Step 1: Generate a Wallet
- Click "Generate New Wallet" in the app
- Copy your Bitcoin address

### Step 2: Visit a Testnet Faucet

**Recommended Faucets:**

1. **Mempool Faucet** (Most Reliable)
   - URL: https://testnet-faucet.mempool.co/
   - Paste your address
   - Click "Send testnet BTC"
   - Usually sends 0.001 BTC (100,000 sats)

2. **Bitcoin Faucet**
   - URL: https://bitcoinfaucet.uo1.net/
   - Enter your address
   - Complete captcha
   - Receive testnet coins

3. **Coin Faucet**
   - URL: https://testnet.coinfaucet.eu/en/
   - Enter address and email
   - Receive testnet Bitcoin

### Step 3: Wait for Confirmation
- Transactions usually confirm in 1-10 minutes
- Click "Refresh Balance" in your wallet
- Your sats will appear!

## 🔍 Check Your Balance

Your wallet automatically:
- ✅ Connects to Blockstream testnet API
- ✅ Fetches your real balance from blockchain
- ✅ Shows balance in BTC and satoshis
- ✅ Updates when you click refresh

## 💾 Where Are Sats Stored?

**On the Blockchain!** Not on your computer.

- Your **private key** is stored locally (in `wallet_data.json`)
- Your **sats** are stored on the Bitcoin testnet blockchain
- Your wallet **reads** the balance from the network
- You **control** the sats with your private key

## 🎓 Understanding Bitcoin Storage

```
Your Computer:
├── Private Key (wallet_data.json) ← Controls your sats
└── Wallet App ← Reads balance from blockchain

Bitcoin Testnet Blockchain:
└── Your Address → Balance: 0.001 BTC (100,000 sats) ← Sats stored here!
```

## 🚀 Quick Start

1. Generate wallet → Get address
2. Visit faucet → Paste address
3. Wait 5-10 minutes
4. Refresh balance → See your sats!

## ⚠️ Important Notes

- **Testnet only** - Not real Bitcoin
- **Free to use** - Faucets give free testnet coins
- **Rate limits** - Most faucets limit requests (once per hour/day)
- **Network delays** - Transactions take time to confirm
- **Keep private key safe** - Anyone with it controls your sats!

## 🔗 View on Block Explorer

Check your address on:
- https://blockstream.info/testnet/
- https://mempool.space/testnet

Just paste your address to see:
- Current balance
- Transaction history
- Confirmation status

---

**Remember**: Sats live on the blockchain. Your wallet is just a window to view and control them!

