#!/usr/bin/env python3
"""
Flask Web Application for Bitcoin Wallet Demo
==============================================
Web interface for the educational Bitcoin wallet.
"""

from flask import Flask, render_template, jsonify, request
from bitcoin_wallet import BitcoinWallet
from wallet_manager import WalletManager
from blockchain_api import BlockchainAPI
import json

app = Flask(__name__)

# Enable CORS if available (optional for localhost)
try:
    from flask_cors import CORS
    CORS(app)
except ImportError:
    pass  # Not needed for localhost

# Initialize managers
wallet_manager = WalletManager()
blockchain_api = BlockchainAPI()


@app.route('/')
def index():
    """Render the main wallet interface."""
    return render_template('index.html')


@app.route('/api/create-wallet', methods=['POST'])
def create_wallet():
    """Create a new Bitcoin wallet."""
    try:
        wallet = BitcoinWallet()
        wallet_info = wallet.get_wallet_info()
        
        # Save wallet to persistent storage
        wallet_manager.save_wallet(wallet_info['address'], wallet_info)
        
        # Get initial balance
        balance = blockchain_api.get_balance(wallet_info['address'])
        wallet_info['balance'] = balance
        
        return jsonify({
            'success': True,
            'wallet': wallet_info
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/wallet-info', methods=['GET'])
def get_wallet_info():
    """Get detailed wallet information."""
    try:
        address = request.args.get('address')
        if not address:
            return jsonify({
                'success': False,
                'error': 'Address parameter required'
            }), 400
        
        # Get wallet from storage
        wallet_info = wallet_manager.get_wallet(address)
        
        if not wallet_info:
            return jsonify({
                'success': False,
                'error': 'Wallet not found'
            }), 404
        
        # Get current balance from blockchain
        balance = blockchain_api.get_balance(address)
        wallet_info['balance'] = balance
        
        return jsonify({
            'success': True,
            'wallet': wallet_info
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/balance', methods=['GET'])
def get_balance():
    """Get balance for an address."""
    try:
        address = request.args.get('address')
        if not address:
            return jsonify({
                'success': False,
                'error': 'Address parameter required'
            }), 400
        
        balance = blockchain_api.get_balance(address)
        
        return jsonify({
            'success': True,
            'address': address,
            'balance': balance,
            'balance_sats': int(balance * 100000000)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/transactions', methods=['GET'])
def get_transactions():
    """Get transaction history for an address."""
    try:
        address = request.args.get('address')
        if not address:
            return jsonify({
                'success': False,
                'error': 'Address parameter required'
            }), 400
        
        # Get transactions from blockchain
        blockchain_txs = blockchain_api.get_transactions(address, limit=50)
        
        # Get local transaction history
        local_txs = wallet_manager.get_transactions(address)
        
        # Merge and format
        all_txs = []
        for tx in blockchain_txs:
            # Check if we have a memo for this transaction
            memo = wallet_manager.get_memo(tx.get('txid', ''))
            tx['memo'] = memo if memo else ''
            all_txs.append(tx)
        
        # Sort by timestamp (newest first)
        all_txs.sort(key=lambda x: x.get('timestamp', 0), reverse=True)
        
        return jsonify({
            'success': True,
            'address': address,
            'transactions': all_txs,
            'count': len(all_txs)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/memo', methods=['POST'])
def add_memo():
    """Add or update a memo for an address or transaction."""
    try:
        data = request.get_json()
        address = data.get('address')
        txid = data.get('txid')  # Optional: memo for specific transaction
        memo = data.get('memo', '')
        
        if not address and not txid:
            return jsonify({
                'success': False,
                'error': 'Address or txid required'
            }), 400
        
        # Use txid as key if provided, otherwise use address
        key = txid if txid else address
        wallet_manager.add_memo(key, memo)
        
        return jsonify({
            'success': True,
            'message': 'Memo saved successfully'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/memo', methods=['GET'])
def get_memo():
    """Get memo for an address or transaction."""
    try:
        address = request.args.get('address')
        txid = request.args.get('txid')
        
        if not address and not txid:
            return jsonify({
                'success': False,
                'error': 'Address or txid required'
            }), 400
        
        key = txid if txid else address
        memo = wallet_manager.get_memo(key)
        
        return jsonify({
            'success': True,
            'memo': memo if memo else ''
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/wallets', methods=['GET'])
def get_all_wallets():
    """Get all saved wallets with balances."""
    try:
        wallets = wallet_manager.get_all_wallets()
        
        # Get balances for all wallets
        wallets_with_balance = []
        for address, wallet_info in wallets.items():
            balance = blockchain_api.get_balance(address)
            wallet_info['balance'] = balance
            wallets_with_balance.append(wallet_info)
        
        return jsonify({
            'success': True,
            'wallets': wallets_with_balance,
            'count': len(wallets_with_balance)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/utxos', methods=['GET'])
def get_utxos():
    """Get UTXOs for an address (needed for sending transactions)."""
    try:
        address = request.args.get('address')
        if not address:
            return jsonify({
                'success': False,
                'error': 'Address parameter required'
            }), 400
        
        utxos = blockchain_api.get_utxos(address)
        
        return jsonify({
            'success': True,
            'address': address,
            'utxos': utxos,
            'count': len(utxos)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/explain-process', methods=['GET'])
def explain_process():
    """Get explanation of the wallet creation process."""
    return jsonify({
        'success': True,
        'steps': [
            {
                'step': 1,
                'title': 'Generate Private Key',
                'description': 'Create a cryptographically secure 32-byte (256-bit) random number. This is your secret key that must be kept secure.',
                'details': 'The private key is generated using Python\'s secrets module, which uses a cryptographically secure random number generator.'
            },
            {
                'step': 2,
                'title': 'Derive Public Key',
                'description': 'Derive the public key from the private key using ECDSA (Elliptic Curve Digital Signature Algorithm) on the secp256k1 curve.',
                'details': 'Public Key = Private Key × Generator Point. This is a one-way function - easy to compute, impossible to reverse.'
            },
            {
                'step': 3,
                'title': 'Hash Public Key',
                'description': 'Hash the public key using SHA256, then RIPEMD160 to create a 20-byte hash (Hash160).',
                'details': 'Hash160 = RIPEMD160(SHA256(public_key)). This creates a shorter, more manageable representation.'
            },
            {
                'step': 4,
                'title': 'Add Version Byte',
                'description': 'Add a version byte to indicate the network: 0x6f for testnet, 0x00 for mainnet.',
                'details': 'This allows the same address format to work on different Bitcoin networks.'
            },
            {
                'step': 5,
                'title': 'Calculate Checksum',
                'description': 'Calculate a 4-byte checksum using double SHA256 to detect errors in the address.',
                'details': 'Checksum = SHA256(SHA256(version + hash160))[:4]. This prevents typos when entering addresses.'
            },
            {
                'step': 6,
                'title': 'Base58Check Encoding',
                'description': 'Encode the final bytes (version + hash160 + checksum) using Base58 encoding.',
                'details': 'Base58 removes confusing characters (0, O, I, l) to make addresses more readable and less error-prone.'
            }
        ]
    })


if __name__ == '__main__':
    print("\n" + "="*60)
    print("Bitcoin Wallet Demo - Web Interface")
    print("="*60)
    print("\n⚠️  SECURITY DISCLAIMER:")
    print("   This is an EDUCATIONAL DEMO for learning purposes only.")
    print("   Uses TESTNET only - NOT for real Bitcoin transactions.")
    print("   Do NOT use this code in production.")
    print("\n🚀 Starting web server...")
    print("   Open your browser and navigate to: http://localhost:3000")
    print("   Press Ctrl+C to stop the server\n")
    print("="*60 + "\n")
    
    app.run(debug=True, host='127.0.0.1', port=3000)

