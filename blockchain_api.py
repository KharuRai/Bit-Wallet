#!/usr/bin/env python3
"""
Blockchain API - Interact with Bitcoin testnet blockchain
Uses Blockstream API for testnet
"""

import requests
import time
from typing import Dict, List, Optional

TESTNET_API_BASE = 'https://blockstream.info/testnet/api'


class BlockchainAPI:
    """Interface to Bitcoin testnet blockchain via Blockstream API."""
    
    def __init__(self):
        self.base_url = TESTNET_API_BASE
    
    def get_address_info(self, address: str) -> Dict:
        """
        Get address information including balance and transaction count.
        
        Returns:
            dict: Address info with balance, tx_count, etc.
        """
        try:
            url = f"{self.base_url}/address/{address}"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error fetching address info: {e}")
            return {
                'address': address,
                'chain_stats': {'funded_txo_sum': 0, 'spent_txo_sum': 0, 'tx_count': 0},
                'mempool_stats': {'funded_txo_sum': 0, 'spent_txo_sum': 0, 'tx_count': 0}
            }
    
    def get_balance(self, address: str) -> float:
        """
        Get balance for an address in BTC.
        
        Returns:
            float: Balance in BTC
        """
        try:
            info = self.get_address_info(address)
            chain_stats = info.get('chain_stats', {})
            mempool_stats = info.get('mempool_stats', {})
            
            # Calculate balance: funded - spent (both confirmed and unconfirmed)
            funded = (chain_stats.get('funded_txo_sum', 0) + 
                     mempool_stats.get('funded_txo_sum', 0))
            spent = (chain_stats.get('spent_txo_sum', 0) + 
                    mempool_stats.get('spent_txo_sum', 0))
            
            # Convert from satoshis to BTC
            balance_sats = funded - spent
            balance_btc = balance_sats / 100000000.0
            
            return balance_btc
        except Exception as e:
            print(f"Error getting balance: {e}")
            return 0.0
    
    def get_transactions(self, address: str, limit: int = 25) -> List[Dict]:
        """
        Get transaction history for an address.
        
        Returns:
            list: List of transaction summaries
        """
        try:
            url = f"{self.base_url}/address/{address}/txs"
            params = {'limit': limit}
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            txs = response.json()
            
            # Format transactions
            formatted_txs = []
            for tx in txs:
                # Find if this address is sender or receiver
                vin_total = sum(vout.get('value', 0) for vout in tx.get('vin', []))
                vout_total = sum(vout.get('value', 0) for vout in tx.get('vout', []))
                
                # Check if address received or sent
                is_receiver = any(
                    addr == address 
                    for vout in tx.get('vout', [])
                    for addr in vout.get('scriptpubkey_address', '')
                )
                
                formatted_tx = {
                    'txid': tx.get('txid'),
                    'status': 'confirmed' if tx.get('status', {}).get('confirmed') else 'pending',
                    'block_height': tx.get('status', {}).get('block_height'),
                    'timestamp': tx.get('status', {}).get('block_time', int(time.time())),
                    'fee': tx.get('fee', 0) / 100000000.0 if tx.get('fee') else 0,
                    'type': 'received' if is_receiver else 'sent',
                    'value': abs(vout_total - vin_total) / 100000000.0
                }
                formatted_txs.append(formatted_tx)
            
            return formatted_txs
        except Exception as e:
            print(f"Error fetching transactions: {e}")
            return []
    
    def get_utxos(self, address: str) -> List[Dict]:
        """
        Get unspent transaction outputs (UTXOs) for an address.
        Needed for building transactions.
        
        Returns:
            list: List of UTXOs
        """
        try:
            url = f"{self.base_url}/address/{address}/utxo"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            utxos = response.json()
            
            formatted_utxos = []
            for utxo in utxos:
                formatted_utxos.append({
                    'txid': utxo.get('txid'),
                    'vout': utxo.get('vout'),
                    'value': utxo.get('value', 0) / 100000000.0,  # Convert to BTC
                    'value_sats': utxo.get('value', 0),
                    'status': utxo.get('status', {})
                })
            
            return formatted_utxos
        except Exception as e:
            print(f"Error fetching UTXOs: {e}")
            return []
    
    def broadcast_transaction(self, tx_hex: str) -> Dict:
        """
        Broadcast a signed transaction to the network.
        
        Args:
            tx_hex: Hex-encoded transaction
            
        Returns:
            dict: Result with txid if successful
        """
        try:
            url = f"{self.base_url}/tx"
            response = requests.post(url, data=tx_hex, timeout=30)
            response.raise_for_status()
            return {'success': True, 'txid': response.text.strip()}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def get_transaction_status(self, txid: str) -> Dict:
        """
        Get status of a transaction.
        
        Returns:
            dict: Transaction status
        """
        try:
            url = f"{self.base_url}/tx/{txid}"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            tx = response.json()
            
            return {
                'txid': tx.get('txid'),
                'confirmed': tx.get('status', {}).get('confirmed', False),
                'block_height': tx.get('status', {}).get('block_height'),
                'confirmations': tx.get('status', {}).get('block_height', 0) if tx.get('status', {}).get('confirmed') else 0
            }
        except Exception as e:
            return {'error': str(e)}

