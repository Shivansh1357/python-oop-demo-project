#!/usr/bin/env python3
"""
Quick test script to verify the FastAPI server is working.
Run this after starting the server with: python run_server.py
"""
import httpx
import json


def test_api():
    base_url = "http://127.0.0.1:8000"
    
    print("Testing FastAPI OOP Demo Server...")
    
    # Test health endpoint
    print("1. Testing health endpoint...")
    with httpx.Client() as client:
        response = client.get(f"{base_url}/health")
        print(f"   GET /health -> {response.status_code}: {response.json()}")
        assert response.status_code == 200
    
    # Test CRUD flow
    print("2. Testing CRUD flow...")
    with httpx.Client() as client:
        # Create product
        product_data = {
            "id": "test-123",
            "name": "Test Product",
            "price_cents": 2999,
            "currency": "INR",
            "description": "A test product"
        }
        
        print("   Creating product...")
        response = client.post(f"{base_url}/api/products/", json=product_data)
        print(f"   POST /api/products/ -> {response.status_code}")
        assert response.status_code == 201
        created_product = response.json()
        print(f"   Created: {created_product}")
        
        # Get product
        print("   Getting product...")
        response = client.get(f"{base_url}/api/products/test-123")
        print(f"   GET /api/products/test-123 -> {response.status_code}")
        assert response.status_code == 200
        
        # List products
        print("   Listing products...")
        response = client.get(f"{base_url}/api/products/")
        print(f"   GET /api/products/ -> {response.status_code}")
        assert response.status_code == 200
        products = response.json()
        print(f"   Found {len(products)} products")
        
        # Update product
        print("   Updating product...")
        update_data = {"name": "Updated Product", "price_cents": 3999}
        response = client.patch(f"{base_url}/api/products/test-123", json=update_data)
        print(f"   PATCH /api/products/test-123 -> {response.status_code}")
        assert response.status_code == 200
        
        # Delete product
        print("   Deleting product...")
        response = client.delete(f"{base_url}/api/products/test-123")
        print(f"   DELETE /api/products/test-123 -> {response.status_code}")
        assert response.status_code == 204
        
        # Verify deletion
        print("   Verifying deletion...")
        response = client.get(f"{base_url}/api/products/test-123")
        print(f"   GET /api/products/test-123 -> {response.status_code}")
        assert response.status_code == 404
    
    print("✅ All tests passed! FastAPI OOP Demo is working correctly.")
    print("📖 Visit http://127.0.0.1:8000/docs for Swagger UI")


if __name__ == "__main__":
    try:
        test_api()
    except httpx.ConnectError:
        print("❌ Could not connect to server. Make sure to run: python run_server.py")
    except Exception as e:
        print(f"❌ Test failed: {e}")
