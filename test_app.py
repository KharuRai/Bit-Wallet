#!/usr/bin/env python3
"""Quick test script for the Flask app."""

from app import app
import json

def test_app():
    """Test the Flask app endpoints."""
    with app.test_client() as client:
        # Test explain-process endpoint
        print("Testing /api/explain-process...")
        response = client.get('/api/explain-process')
        data = response.get_json()
        if data and data.get('success'):
            print("✅ Explain process endpoint works!")
            print(f"   Found {len(data.get('steps', []))} steps")
        else:
            print("❌ Explain process endpoint failed")
        
        # Test create-wallet endpoint
        print("\nTesting /api/create-wallet...")
        response = client.post('/api/create-wallet')
        data = response.get_json()
        if data and data.get('success'):
            wallet = data.get('wallet', {})
            print("✅ Create wallet endpoint works!")
            print(f"   Address: {wallet.get('address', 'N/A')}")
            print(f"   Network: {wallet.get('network', 'N/A')}")
        else:
            print("❌ Create wallet endpoint failed")
        
        # Test index page
        print("\nTesting index page...")
        response = client.get('/')
        if response.status_code == 200:
            print("✅ Index page loads successfully!")
        else:
            print(f"❌ Index page failed with status {response.status_code}")

if __name__ == '__main__':
    print("="*60)
    print("Testing Bitcoin Wallet Flask App")
    print("="*60 + "\n")
    test_app()
    print("\n" + "="*60)
    print("Test completed!")
    print("="*60)

