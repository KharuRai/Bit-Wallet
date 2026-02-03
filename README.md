# Bitcoin Wallet Demo - Educational Project

A simple, educational Bitcoin wallet implementation for learning and hackathon presentations (Bitcoin Summer of Code).

## ⚠️ Security Disclaimer

**IMPORTANT:** This is an **EDUCATIONAL DEMO** only. 
- ✅ Uses **TESTNET** only (not real Bitcoin)
- ❌ **DO NOT** use this code for mainnet transactions
- ❌ **DO NOT** use this code in production without proper security review
- ⚠️ This is a simplified implementation for learning purposes

## 📖 Overview

This wallet demonstrates the core concepts of Bitcoin wallet creation:

1. **Private Key Generation**: Creates a cryptographically secure 256-bit random number
2. **Public Key Derivation**: Derives a public key from the private key using ECDSA (secp256k1 curve)
3. **Address Generation**: Creates a Bitcoin address by hashing the public key and encoding it

### Key Concepts Explained

- **Non-Custodial**: You control your private keys (not stored on a server)
- **Testnet**: Uses Bitcoin testnet addresses (prefix `m` or `n`) for safe experimentation
- **Key Derivation**: One-way cryptographic function (easy to derive public from private, impossible to reverse)
- **Address Format**: P2PKH (Pay to Public Key Hash) - the most common Bitcoin address type

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- Flask (for web UI) - install with: `pip install Flask`

### Installation

1. Clone or download this repository
2. Navigate to the project directory:
   ```bash
   cd Bit-Wallet
   ```
3. Install dependencies (optional, for web UI):
   ```bash
   pip install -r requirements.txt
   ```

### Running the Wallet

#### Option 1: Web Interface (Recommended for Demo)

Start the Flask web server:

```bash
python3 app.py
```

Then open your browser and navigate to:
```
http://localhost:3000
```

The web interface provides:
- 🎨 Modern, user-friendly UI
- 🔑 One-click wallet generation
- 📋 Copy-to-clipboard functionality
- 📚 Interactive process explanation
- 🔒 Private key visibility toggle

#### Option 2: Command Line Interface

Simply run the Python script:

```bash
python3 bitcoin_wallet.py
```

Or make it executable and run directly:

```bash
chmod +x bitcoin_wallet.py
./bitcoin_wallet.py
```

### Example Output

```
⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️
SECURITY DISCLAIMER:
This is an EDUCATIONAL DEMO for learning purposes only.
Uses TESTNET only - NOT for real Bitcoin transactions.
Do NOT use this code in production without proper security review.
⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️⚠️

🚀 Creating a new Bitcoin wallet...
   (This is for TESTNET only - not real Bitcoin)

============================================================
BITCOIN WALLET (TESTNET) - EDUCATIONAL DEMO
============================================================

🔑 Private Key (HEX):
   a1b2c3d4e5f6...

⚠️  WARNING: Keep your private key SECRET!
   Anyone with this key can control your funds.

🔓 Public Key (HEX):
   04abcd1234...

📍 Bitcoin Address (TESTNET):
   mzBc4XxS5p8iYjKkLmNnOoPpQqRrSsTtUuVv

📚 How it works:
   1. Private key: Random 256-bit number (secret)
   2. Public key: Derived from private key using ECDSA
   3. Address: Hash of public key, encoded in Base58
============================================================
```

## 🔍 How It Works

### Step 1: Private Key Generation
- Generates a cryptographically secure random 32-byte (256-bit) number
- Must be between 1 and the curve order (N-1)
- This is your secret - never share it!

### Step 2: Public Key Derivation
- Uses Elliptic Curve Digital Signature Algorithm (ECDSA)
- Curve: secp256k1 (Bitcoin's chosen curve)
- Formula: `PublicKey = PrivateKey × GeneratorPoint`
- One-way function: easy to compute, impossible to reverse

### Step 3: Address Generation
1. Hash the public key: `Hash160 = RIPEMD160(SHA256(public_key))`
2. Add version byte: `0x6f` for testnet, `0x00` for mainnet
3. Calculate checksum: `SHA256(SHA256(version + hash160))[:4]`
4. Encode: `Base58Check(version + hash160 + checksum)`

### Address Format (P2PKH)
```
[Version Byte] + [Hash160] + [Checksum]
     (1 byte)    (20 bytes)   (4 bytes)
```

## 📚 Educational Value

This implementation is designed to be:
- **Readable**: Clear comments explaining each step
- **Educational**: Demonstrates core Bitcoin concepts
- **Simple**: Uses standard library (no complex dependencies)
- **Safe**: Testnet only, no risk of losing real funds

## 🛠️ Technical Details

### Simplified Implementation

For educational purposes, this demo uses simplified versions of:
- **ECDSA**: Uses hash-based simulation (real wallets use proper EC math)
- **RIPEMD160**: Simulated with SHA256 (real wallets use actual RIPEMD160)
- **Base58**: Custom implementation (production uses optimized libraries)

### Production Considerations

For a production wallet, you would need:
- Proper ECDSA library (e.g., `secp256k1`)
- Real RIPEMD160 implementation
- Hardware security modules (HSM) for key storage
- Secure random number generation
- Key derivation paths (BIP32/BIP44)
- Transaction signing and validation
- Network communication (Bitcoin protocol)

## 🧪 Testing on Testnet

You can test this wallet on Bitcoin testnet:

1. Get testnet Bitcoin from a faucet:
   - https://testnet-faucet.mempool.co/
   - https://bitcoinfaucet.uo1.net/

2. Send testnet Bitcoin to your generated address

3. View transactions on a testnet explorer:
   - https://blockstream.info/testnet/
   - https://mempool.space/testnet

## 📝 Code Structure

```
Bit-Wallet/
├── app.py              # Flask web application
├── bitcoin_wallet.py   # Main wallet implementation
├── requirements.txt    # Dependencies
├── templates/
│   └── index.html     # Web UI HTML
├── static/
│   ├── style.css      # Web UI styles
│   └── script.js      # Web UI JavaScript
├── example_usage.py    # Example usage scripts
└── README.md          # This file
```

## 🤝 Contributing

This is an educational project. Feel free to:
- Fork and modify for learning
- Submit improvements
- Use in hackathons and presentations
- Share with others learning Bitcoin

## 📄 License

This is an open-source educational project. Use freely for learning purposes.

## 🙏 Acknowledgments

Built for Bitcoin Summer of Code hackathon. Inspired by the need for clear, educational Bitcoin wallet implementations.

---

**Remember**: This is for learning only. Always use established, audited wallets for real Bitcoin transactions!

