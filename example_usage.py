#!/usr/bin/env python3
"""
Example Usage of Bitcoin Wallet
================================
This script demonstrates how to use the BitcoinWallet class programmatically.
"""

from bitcoin_wallet import BitcoinWallet


def example_create_multiple_wallets():
    """Example: Create multiple wallets."""
    print("Creating 3 test wallets...\n")
    
    wallets = []
    for i in range(3):
        wallet = BitcoinWallet()
        wallets.append(wallet)
        print(f"Wallet {i+1}:")
        print(f"  Address: {wallet.address}")
        print(f"  Private Key (first 16 chars): {wallet.private_key.hex()[:16]}...")
        print()
    
    return wallets


def example_wallet_info():
    """Example: Get wallet information as dictionary."""
    print("Creating a wallet and getting info...\n")
    
    wallet = BitcoinWallet()
    info = wallet.get_wallet_info()
    
    print("Wallet Information:")
    for key, value in info.items():
        print(f"  {key}: {value}")
    print()
    
    return wallet


def example_key_derivation_steps():
    """Example: Show the key derivation process step by step."""
    print("Demonstrating key derivation process...\n")
    
    # Step 1: Generate private key
    private_key = BitcoinWallet.generate_private_key()
    print(f"Step 1 - Private Key Generated:")
    print(f"  Hex: {private_key.hex()}")
    print(f"  Length: {len(private_key)} bytes (256 bits)")
    print()
    
    # Step 2: Derive public key
    public_key = BitcoinWallet.derive_public_key(private_key)
    print(f"Step 2 - Public Key Derived:")
    print(f"  Hex: {public_key.hex()[:66]}...")
    print(f"  Length: {len(public_key)} bytes (uncompressed format)")
    print(f"  Format: 0x04 (uncompressed) + 32 bytes X + 32 bytes Y")
    print()
    
    # Step 3: Hash public key
    hash160 = BitcoinWallet.hash160(public_key)
    print(f"Step 3 - Public Key Hashed (Hash160):")
    print(f"  Hex: {hash160.hex()}")
    print(f"  Length: {len(hash160)} bytes")
    print(f"  Process: SHA256(public_key) → RIPEMD160(result)")
    print()
    
    # Step 4: Create address
    address = BitcoinWallet.derive_address(public_key, testnet=True)
    print(f"Step 4 - Bitcoin Address Created:")
    print(f"  Address: {address}")
    print(f"  Network: Testnet (version byte: 0x6f)")
    print(f"  Format: Base58Check(version + hash160 + checksum)")
    print()


if __name__ == "__main__":
    print("="*60)
    print("BITCOIN WALLET - EXAMPLE USAGE")
    print("="*60)
    print()
    
    # Example 1: Create multiple wallets
    print("Example 1: Creating Multiple Wallets")
    print("-" * 60)
    wallets = example_create_multiple_wallets()
    
    # Example 2: Get wallet info
    print("\nExample 2: Getting Wallet Information")
    print("-" * 60)
    wallet = example_wallet_info()
    
    # Example 3: Step-by-step derivation
    print("\nExample 3: Key Derivation Process")
    print("-" * 60)
    example_key_derivation_steps()
    
    print("="*60)
    print("Examples completed!")
    print("="*60)

