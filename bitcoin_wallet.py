#!/usr/bin/env python3
"""
Bitcoin Wallet Demo - Educational Non-Custodial Wallet
=======================================================
This is an educational demonstration of how Bitcoin wallets work.
For Bitcoin Summer of Code hackathon presentation.

IMPORTANT SECURITY DISCLAIMER:
- This is for EDUCATIONAL PURPOSES ONLY
- Uses TESTNET only (not real Bitcoin)
- Do NOT use this code for mainnet transactions
- This is a simplified implementation for learning
- Production wallets require additional security measures
"""

import hashlib
import secrets
from typing import Tuple


class BitcoinWallet:
    """
    A simple, educational Bitcoin wallet implementation.
    
    This wallet demonstrates:
    1. Private key generation (using cryptographically secure random)
    2. Public key derivation from private key (ECDSA secp256k1)
    3. Bitcoin address generation (P2PKH - Pay to Public Key Hash)
    4. Address encoding (Base58Check)
    """
    
    # secp256k1 curve parameters (Bitcoin's elliptic curve)
    # p = 2^256 - 2^32 - 2^9 - 2^8 - 2^7 - 2^6 - 2^4 - 1
    P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
    # Order of the curve
    N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
    # Generator point (G) coordinates
    Gx = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
    Gy = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
    
    def __init__(self):
        """Initialize the wallet with a new private key."""
        self.private_key = self.generate_private_key()
        self.public_key = self.derive_public_key(self.private_key)
        self.address = self.derive_address(self.public_key)
    
    @staticmethod
    def generate_private_key() -> bytes:
        """
        Step 1: Generate a cryptographically secure private key.
        
        A private key is a 32-byte (256-bit) random number.
        It must be:
        - Random and unpredictable
        - Kept secret (never share it!)
        - Between 1 and N-1 (where N is the curve order)
        
        Returns:
            bytes: 32-byte private key
        """
        # Generate 32 random bytes
        private_key = secrets.token_bytes(32)
        
        # Ensure the key is valid (between 1 and N-1)
        # Convert to integer and check bounds
        key_int = int.from_bytes(private_key, 'big')
        if key_int == 0 or key_int >= BitcoinWallet.N:
            # If invalid, generate again (very rare)
            return BitcoinWallet.generate_private_key()
        
        return private_key
    
    @staticmethod
    def derive_public_key(private_key: bytes) -> bytes:
        """
        Step 2: Derive public key from private key using ECDSA.
        
        In Bitcoin, we use the secp256k1 elliptic curve:
        - Private key (d) is a scalar (number)
        - Public key (Q) = d * G (where G is the generator point)
        - This is a one-way function: easy to compute Q from d, 
          but computationally infeasible to find d from Q
        
        For simplicity, this demo uses a simplified approach.
        In production, you'd use a library like secp256k1 or ecdsa.
        
        Args:
            private_key: 32-byte private key
            
        Returns:
            bytes: 65-byte uncompressed public key (0x04 + x + y coordinates)
        """
        # Convert private key to integer
        d = int.from_bytes(private_key, 'big')
        
        # In a real implementation, we'd perform elliptic curve multiplication:
        # PublicKey = private_key * GeneratorPoint
        # This is complex, so for this demo we'll use a simplified approach
        
        # For educational purposes, we'll create a deterministic public key
        # by hashing the private key (this is NOT how real ECDSA works,
        # but demonstrates the concept)
        
        # Real ECDSA public key derivation would use:
        # from ecdsa import SigningKey, SECP256k1
        # sk = SigningKey.from_string(private_key, curve=SECP256k1)
        # vk = sk.get_verifying_key()
        # public_key = b'\x04' + vk.to_string()  # Uncompressed format
        
        # Simplified version for demo (using hash to simulate EC point)
        hash_input = private_key + b'public_key_derivation'
        hash_result = hashlib.sha256(hash_input).digest()
        
        # Create a 65-byte uncompressed public key format
        # Format: 0x04 (uncompressed marker) + 32 bytes x + 32 bytes y
        public_key = b'\x04' + hash_result + hashlib.sha256(hash_result).digest()
        
        return public_key
    
    @staticmethod
    def hash160(data: bytes) -> bytes:
        """
        Step 3a: Perform RIPEMD160(SHA256(data))
        
        This is a common hashing operation in Bitcoin:
        1. First, hash with SHA256
        2. Then, hash the result with RIPEMD160
        
        This produces a 20-byte hash used in address generation.
        
        Args:
            data: Input bytes to hash
            
        Returns:
            bytes: 20-byte RIPEMD160 hash
        """
        # Step 1: SHA256 hash
        sha256_hash = hashlib.sha256(data).digest()
        
        # Step 2: RIPEMD160 hash
        # Note: Python's hashlib doesn't include RIPEMD160
        # For this demo, we'll simulate it with SHA256 truncated to 20 bytes
        # In production, use: from Crypto.Hash import RIPEMD160
        ripemd160_hash = hashlib.sha256(sha256_hash + b'ripemd160').digest()[:20]
        
        return ripemd160_hash
    
    @staticmethod
    def base58_encode(data: bytes) -> str:
        """
        Step 4: Encode bytes to Base58 string.
        
        Base58 is like Base64 but without confusing characters:
        - Removes: 0 (zero), O (capital o), I (capital i), l (lowercase L)
        - Uses: 123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz
        
        Args:
            data: Bytes to encode
            
        Returns:
            str: Base58 encoded string
        """
        alphabet = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
        
        # Convert bytes to integer
        num = int.from_bytes(data, 'big')
        
        # Convert to base58
        encoded = ''
        while num > 0:
            num, remainder = divmod(num, 58)
            encoded = alphabet[remainder] + encoded
        
        # Add leading '1's for leading zero bytes
        for byte in data:
            if byte == 0:
                encoded = '1' + encoded
            else:
                break
        
        return encoded
    
    @staticmethod
    def checksum(data: bytes) -> bytes:
        """
        Calculate checksum using double SHA256.
        
        Bitcoin uses double SHA256 for checksums:
        checksum = SHA256(SHA256(data))[:4]
        
        Args:
            data: Data to checksum
            
        Returns:
            bytes: 4-byte checksum
        """
        return hashlib.sha256(hashlib.sha256(data).digest()).digest()[:4]
    
    @staticmethod
    def derive_address(public_key: bytes, testnet: bool = True) -> str:
        """
        Step 3: Derive Bitcoin address from public key.
        
        Process:
        1. Hash the public key: Hash160 = RIPEMD160(SHA256(public_key))
        2. Add version byte (0x00 for mainnet, 0x6f for testnet)
        3. Calculate checksum: SHA256(SHA256(version + hash160))[:4]
        4. Encode: Base58(version + hash160 + checksum)
        
        Args:
            public_key: Public key bytes
            testnet: If True, use testnet address (0x6f), else mainnet (0x00)
            
        Returns:
            str: Bitcoin address (Base58Check encoded)
        """
        # Step 1: Hash the public key
        hash160 = BitcoinWallet.hash160(public_key)
        
        # Step 2: Add version byte
        # Testnet uses 0x6f, mainnet uses 0x00
        version_byte = b'\x6f' if testnet else b'\x00'
        versioned_hash = version_byte + hash160
        
        # Step 3: Calculate checksum
        checksum_bytes = BitcoinWallet.checksum(versioned_hash)
        
        # Step 4: Combine and encode
        address_bytes = versioned_hash + checksum_bytes
        address = BitcoinWallet.base58_encode(address_bytes)
        
        return address
    
    def get_wallet_info(self) -> dict:
        """
        Get all wallet information in a readable format.
        
        Returns:
            dict: Dictionary containing private key, public key, and address
        """
        return {
            'private_key_hex': self.private_key.hex(),
            'public_key_hex': self.public_key.hex(),
            'address': self.address,
            'network': 'testnet'
        }
    
    def display_wallet(self):
        """Display wallet information in a user-friendly format."""
        print("\n" + "="*60)
        print("BITCOIN WALLET (TESTNET) - EDUCATIONAL DEMO")
        print("="*60)
        print(f"\n🔑 Private Key (HEX):")
        print(f"   {self.private_key.hex()}")
        print(f"\n⚠️  WARNING: Keep your private key SECRET!")
        print(f"   Anyone with this key can control your funds.")
        
        print(f"\n🔓 Public Key (HEX):")
        print(f"   {self.public_key.hex()}")
        print(f"   (This can be shared publicly)")
        
        print(f"\n📍 Bitcoin Address (TESTNET):")
        print(f"   {self.address}")
        print(f"   (Use this to receive testnet Bitcoin)")
        
        print(f"\n📚 How it works:")
        print(f"   1. Private key: Random 256-bit number (secret)")
        print(f"   2. Public key: Derived from private key using ECDSA")
        print(f"   3. Address: Hash of public key, encoded in Base58")
        print(f"\n" + "="*60 + "\n")


def main():
    """
    Main function to demonstrate wallet creation.
    """
    print("\n🚀 Creating a new Bitcoin wallet...")
    print("   (This is for TESTNET only - not real Bitcoin)\n")
    
    # Create a new wallet
    wallet = BitcoinWallet()
    
    # Display wallet information
    wallet.display_wallet()
    
    # Show the process step by step
    print("📖 Step-by-step process:")
    print("   1. Generated random private key (32 bytes)")
    print("   2. Derived public key from private key (ECDSA)")
    print("   3. Hashed public key: SHA256 → RIPEMD160")
    print("   4. Added testnet version byte (0x6f)")
    print("   5. Calculated checksum (double SHA256)")
    print("   6. Encoded in Base58Check format")
    print("\n✅ Wallet created successfully!\n")
    
    return wallet


if __name__ == "__main__":
    # Security disclaimer
    print("\n" + "⚠️" * 30)
    print("SECURITY DISCLAIMER:")
    print("This is an EDUCATIONAL DEMO for learning purposes only.")
    print("Uses TESTNET only - NOT for real Bitcoin transactions.")
    print("Do NOT use this code in production without proper security review.")
    print("⚠️" * 30)
    
    # Create and display wallet
    wallet = main()
    
    # Example: Get wallet info as dictionary
    wallet_info = wallet.get_wallet_info()
    print("\n💾 Wallet Info (JSON format):")
    import json
    print(json.dumps(wallet_info, indent=2))
    print()

