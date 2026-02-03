#!/usr/bin/env python3
"""
Wallet Manager - Stores wallets, transactions, and memos
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional

WALLET_DATA_FILE = 'wallet_data.json'


class WalletManager:
    """Manages wallet storage, transactions, and memos."""
    
    def __init__(self):
        self.data_file = WALLET_DATA_FILE
        self.data = self.load_data()
    
    def load_data(self) -> dict:
        """Load wallet data from JSON file."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except:
                return {'wallets': {}, 'transactions': [], 'memos': {}}
        return {'wallets': {}, 'transactions': [], 'memos': {}}
    
    def save_data(self):
        """Save wallet data to JSON file."""
        with open(self.data_file, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def save_wallet(self, address: str, wallet_info: dict):
        """Save a wallet to storage."""
        if 'wallets' not in self.data:
            self.data['wallets'] = {}
        
        self.data['wallets'][address] = {
            'address': address,
            'private_key_hex': wallet_info.get('private_key_hex'),
            'public_key_hex': wallet_info.get('public_key_hex'),
            'network': wallet_info.get('network', 'testnet'),
            'created_at': datetime.now().isoformat()
        }
        self.save_data()
    
    def get_wallet(self, address: str) -> Optional[dict]:
        """Get wallet by address."""
        return self.data.get('wallets', {}).get(address)
    
    def get_all_wallets(self) -> dict:
        """Get all saved wallets."""
        return self.data.get('wallets', {})
    
    def add_transaction(self, tx_hash: str, from_address: str, to_address: str, 
                       amount: float, tx_type: str = 'sent', memo: str = ''):
        """Add a transaction to history."""
        if 'transactions' not in self.data:
            self.data['transactions'] = []
        
        transaction = {
            'tx_hash': tx_hash,
            'from_address': from_address,
            'to_address': to_address,
            'amount': amount,
            'type': tx_type,  # 'sent' or 'received'
            'memo': memo,
            'timestamp': datetime.now().isoformat(),
            'confirmed': False
        }
        
        self.data['transactions'].append(transaction)
        self.save_data()
        return transaction
    
    def get_transactions(self, address: str = None) -> List[dict]:
        """Get transactions, optionally filtered by address."""
        transactions = self.data.get('transactions', [])
        if address:
            return [tx for tx in transactions 
                   if tx.get('from_address') == address or tx.get('to_address') == address]
        return transactions
    
    def add_memo(self, address: str, memo: str):
        """Add or update a memo for an address."""
        if 'memos' not in self.data:
            self.data['memos'] = {}
        
        self.data['memos'][address] = {
            'memo': memo,
            'updated_at': datetime.now().isoformat()
        }
        self.save_data()
    
    def get_memo(self, address: str) -> Optional[str]:
        """Get memo for an address."""
        memo_data = self.data.get('memos', {}).get(address)
        return memo_data.get('memo', '') if memo_data else None
    
    def get_all_memos(self) -> dict:
        """Get all memos."""
        return self.data.get('memos', {})

