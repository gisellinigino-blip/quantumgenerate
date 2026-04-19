#!/usr/bin/env python3
"""
Comprehensive backend API testing for QuantMind Trading Platform with Authentication Gateway
Tests all auth flows, protected routes, and core trading functionality
"""

import requests
import sys
import json
from datetime import datetime
from typing import Dict, Any, Optional

class QuantMindAPITester:
    def __init__(self, base_url="https://trade-intelligence-34.preview.emergentagent.com"):
        self.base_url = base_url
        self.session = requests.Session()
        self.admin_token = None
        self.user_token = None
        self.demo_user_id = None
        self.tests_run = 0
        self.tests_passed = 0
        self.test_results = []

    def log_test(self, name: str, success: bool, details: str = ""):
        """Log test result"""
        self.tests_run += 1
        if success:
            self.tests_passed += 1
            print(f"✅ {name}")
        else:
            print(f"❌ {name} - {details}")
        
        self.test_results.append({
            "name": name,
            "success": success,
            "details": details,
            "timestamp": datetime.now().isoformat()
        })

    def make_request(self, method: str, endpoint: str, data: Optional[Dict] = None, 
                    token: Optional[str] = None, expected_status: int = 200) -> tuple[bool, Dict]:
        """Make HTTP request with optional auth token"""
        url = f"{self.base_url}/api/{endpoint.lstrip('/')}"
        headers = {'Content-Type': 'application/json'}
        
        if token:
            headers['Authorization'] = f'Bearer {token}'
        
        try:
            if method.upper() == 'GET':
                response = self.session.get(url, headers=headers)
            elif method.upper() == 'POST':
                response = self.session.post(url, json=data, headers=headers)
            elif method.upper() == 'DELETE':
                response = self.session.delete(url, headers=headers)
            else:
                return False, {"error": f"Unsupported method: {method}"}

            success = response.status_code == expected_status
            try:
                response_data = response.json()
            except:
                response_data = {"status_code": response.status_code, "text": response.text}
            
            return success, response_data
            
        except Exception as e:
            return False, {"error": str(e)}

    def test_health_endpoint(self):
        """Test public health endpoint"""
        success, data = self.make_request('GET', '/health')
        self.log_test("Health endpoint", success and "status" in data, 
                     f"Response: {data}" if not success else "")

    def test_admin_login(self):
        """Test admin login with correct credentials"""
        admin_data = {
            "identifier": "020725200520",
            "password": "20052010911091"
        }
        success, data = self.make_request('POST', '/auth/admin/login', admin_data)
        
        if success and "token" in data and "user" in data:
            self.admin_token = data["token"]
            user = data["user"]
            is_admin = user.get("role") == "admin"
            self.log_test("Admin login", is_admin, 
                         f"Admin role: {user.get('role')}" if not is_admin else "")
        else:
            self.log_test("Admin login", False, f"Response: {data}")

    def test_admin_login_invalid(self):
        """Test admin login with invalid credentials"""
        admin_data = {
            "identifier": "wrong",
            "password": "wrong"
        }
        success, data = self.make_request('POST', '/auth/admin/login', admin_data, expected_status=401)
        self.log_test("Admin login (invalid credentials)", success, 
                     f"Expected 401, got different response: {data}" if not success else "")

    def test_user_registration(self):
        """Test user registration flow"""
        timestamp = datetime.now().strftime("%H%M%S")
        user_data = {
            "email": f"testuser{timestamp}@quantmind.test",
            "password": "TestPass123!",
            "full_name": f"Test User {timestamp}"
        }
        
        success, data = self.make_request('POST', '/auth/register', user_data)
        pending_status = success and data.get("status") == "pending"
        self.log_test("User registration", pending_status, 
                     f"Expected pending status, got: {data}" if not pending_status else "")

    def test_demo_user_login(self):
        """Test demo user login"""
        demo_data = {
            "email": "demo@quantmind.it",
            "password": "Demo123!"
        }
        success, data = self.make_request('POST', '/auth/login', demo_data)
        
        if success and "token" in data and "user" in data:
            self.user_token = data["token"]
            user = data["user"]
            self.demo_user_id = user.get("id")
            is_approved = user.get("status") == "approved"
            self.log_test("Demo user login", is_approved, 
                         f"User status: {user.get('status')}" if not is_approved else "")
        else:
            self.log_test("Demo user login", False, f"Response: {data}")

    def test_protected_route_without_auth(self):
        """Test accessing protected route without authentication"""
        success, data = self.make_request('GET', '/strategies', expected_status=401)
        self.log_test("Protected route without auth", success, 
                     f"Expected 401, got different response: {data}" if not success else "")

    def test_admin_list_users(self):
        """Test admin user listing"""
        if not self.admin_token:
            self.log_test("Admin list users", False, "No admin token available")
            return
            
        success, data = self.make_request('GET', '/auth/admin/users', token=self.admin_token)
        has_users = success and "users" in data and isinstance(data["users"], list)
        self.log_test("Admin list users", has_users, 
                     f"Response: {data}" if not has_users else f"Found {len(data['users'])} users")

    def test_admin_approve_user(self):
        """Test admin user approval (if demo user needs approval)"""
        if not self.admin_token or not self.demo_user_id:
            self.log_test("Admin approve user", False, "Missing admin token or demo user ID")
            return
            
        success, data = self.make_request('POST', f'/auth/admin/users/{self.demo_user_id}/approve', 
                                        token=self.admin_token)
        approved = success and data.get("status") == "approved"
        self.log_test("Admin approve user", approved, 
                     f"Response: {data}" if not approved else "")

    def test_user_me_endpoint(self):
        """Test /auth/me endpoint with user token"""
        if not self.user_token:
            self.log_test("User /me endpoint", False, "No user token available")
            return
            
        success, data = self.make_request('GET', '/auth/me', token=self.user_token)
        has_user_data = success and "email" in data and "role" in data
        self.log_test("User /me endpoint", has_user_data, 
                     f"Response: {data}" if not has_user_data else "")

    def test_trading_endpoints_with_auth(self):
        """Test core trading endpoints with authentication"""
        if not self.user_token:
            self.log_test("Trading endpoints with auth", False, "No user token available")
            return

        # Test providers endpoint
        success, data = self.make_request('GET', '/providers', token=self.user_token)
        has_providers = success and "providers" in data
        self.log_test("Providers endpoint (authenticated)", has_providers, 
                     f"Response: {data}" if not has_providers else f"Found {len(data.get('providers', []))} providers")

        # Test assets endpoint
        success, data = self.make_request('GET', '/assets', token=self.user_token)
        has_assets = success and "assets" in data
        self.log_test("Assets endpoint (authenticated)", has_assets, 
                     f"Response: {data}" if not has_assets else f"Found {len(data.get('assets', []))} assets")

        # Test strategies endpoint
        success, data = self.make_request('GET', '/strategies', token=self.user_token)
        has_strategies = success and "strategies" in data
        self.log_test("Strategies endpoint (authenticated)", has_strategies, 
                     f"Response: {data}" if not has_strategies else f"Found {len(data.get('strategies', []))} strategies")

        # Test alerts endpoint
        success, data = self.make_request('GET', '/alerts', token=self.user_token)
        has_alerts = success and "alerts" in data
        self.log_test("Alerts endpoint (authenticated)", has_alerts, 
                     f"Response: {data}" if not has_alerts else f"Found {len(data.get('alerts', []))} alerts")

    def test_market_data_endpoints(self):
        """Test market data endpoints"""
        if not self.user_token:
            self.log_test("Market data endpoints", False, "No user token available")
            return

        # Test market quote
        success, data = self.make_request('GET', '/market/quote?symbol=AAPL', token=self.user_token)
        has_quote = success and "symbol" in data
        self.log_test("Market quote endpoint", has_quote, 
                     f"Response: {data}" if not has_quote else "")

        # Test market candles
        success, data = self.make_request('GET', '/market/candles?symbol=AAPL&interval=1d&range=1mo', 
                                        token=self.user_token)
        has_candles = success and "candles" in data and "symbol" in data
        self.log_test("Market candles endpoint", has_candles, 
                     f"Response: {data}" if not has_candles else f"Got {len(data.get('candles', []))} candles")

    def test_consensus_signals(self):
        """Test consensus signals endpoint"""
        if not self.user_token:
            self.log_test("Consensus signals", False, "No user token available")
            return

        consensus_data = {
            "symbol": "AAPL",
            "interval": "1d",
            "range": "3mo",
            "weights": {"rsi": 1.0, "macd": 1.0, "bollinger": 1.0},
            "enabled": {"rsi": True, "macd": True, "bollinger": True}
        }
        
        success, data = self.make_request('POST', '/signals/consensus', consensus_data, token=self.user_token)
        has_signal = success and "signal" in data and "confidence" in data
        self.log_test("Consensus signals endpoint", has_signal, 
                     f"Response: {data}" if not has_signal else f"Signal: {data.get('signal')}, Confidence: {data.get('confidence')}")

    def test_ai_strategy_generation(self):
        """Test AI strategy generation endpoint"""
        if not self.user_token:
            self.log_test("AI strategy generation", False, "No user token available")
            return

        ai_data = {
            "provider": "openai",
            "model": "gpt-4o-mini",
            "goal": "Test strategy for AAPL with conservative risk management"
        }
        
        success, data = self.make_request('POST', '/ai/strategy-generate', ai_data, token=self.user_token)
        has_spec = success and "spec" in data
        self.log_test("AI strategy generation", has_spec, 
                     f"Response: {data}" if not has_spec else "Strategy generated successfully")

    def test_logout(self):
        """Test logout endpoint"""
        if not self.user_token:
            self.log_test("User logout", False, "No user token available")
            return
            
        success, data = self.make_request('POST', '/auth/logout', token=self.user_token)
        self.log_test("User logout", success, 
                     f"Response: {data}" if not success else "")

    def run_all_tests(self):
        """Run comprehensive test suite"""
        print("🚀 Starting QuantMind Authentication & Trading API Tests")
        print("=" * 60)
        
        # Public endpoints
        self.test_health_endpoint()
        
        # Authentication tests
        self.test_admin_login()
        self.test_admin_login_invalid()
        self.test_user_registration()
        self.test_demo_user_login()
        
        # Authorization tests
        self.test_protected_route_without_auth()
        
        # Admin functionality
        self.test_admin_list_users()
        self.test_admin_approve_user()
        
        # User functionality
        self.test_user_me_endpoint()
        
        # Trading platform tests (with auth)
        self.test_trading_endpoints_with_auth()
        self.test_market_data_endpoints()
        self.test_consensus_signals()
        self.test_ai_strategy_generation()
        
        # Cleanup
        self.test_logout()
        
        # Results summary
        print("\n" + "=" * 60)
        print(f"📊 Test Results: {self.tests_passed}/{self.tests_run} passed")
        
        if self.tests_passed == self.tests_run:
            print("🎉 All tests passed!")
            return 0
        else:
            print(f"⚠️  {self.tests_run - self.tests_passed} tests failed")
            return 1

def main():
    tester = QuantMindAPITester()
    return tester.run_all_tests()

if __name__ == "__main__":
    sys.exit(main())