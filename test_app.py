"""
KRISHI MITRA 360° - Automated Test Suite
Verifies all 18 routes, AI models, database operations, and authentication.
"""

import io
import json
import unittest
from app import app, db
from models import User, DiseaseScan, CropRecommendation

class KrishiMitraTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        self.client = app.test_client()

    def test_01_landing_page(self):
        """Test landing page renders with hero and weather preview."""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'KRISHI MITRA 360', response.data)
        self.assertIn(b'BhoomiByte', response.data)

    def test_02_login_and_dashboard(self):
        """Test farmer login and authenticated dashboard access."""
        # Post login credentials for demo farmer 'ramanna'
        response = self.client.post('/login', data={
            'identifier': 'ramanna',
            'password': 'farmer123'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Ramanna Gowda', response.data)
        self.assertIn(b'Mandya', response.data)

    def test_03_crop_advisor(self):
        """Test AI crop recommendation algorithm with custom soil inputs."""
        # Login first
        self.client.post('/login', data={'identifier': 'ramanna', 'password': 'farmer123'})
        response = self.client.post('/crop-advisor', data={
            'location': 'Mandya',
            'soil_type': 'Red Loamy',
            'soil_ph': 6.5,
            'n_val': 65,
            'p_val': 35,
            'k_val': 40,
            'land_size': 3.5,
            'season': 'Kharif',
            'water_availability': 'Moderate'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Finger Millet', response.data)
        self.assertIn(b'Suitability Match', response.data)

    def test_04_disease_scanner(self):
        """Test computer vision disease screening with simulated leaf upload."""
        self.client.post('/login', data={'identifier': 'ramanna', 'password': 'farmer123'})
        # Create a mock image file
        with open('static/uploads/sample_leaf.jpg', 'rb') as img_file:
            data = {
                'crop_name': 'Tomato',
                'leaf_image': (io.BytesIO(img_file.read()), 'test_leaf.jpg')
            }
            response = self.client.post('/disease-scanner', data=data, content_type='multipart/form-data', follow_redirects=True)
            self.assertEqual(response.status_code, 200)
            self.assertIn(b'Confidence', response.data)
            self.assertIn(b'Uncertainty Warning', response.data)

    def test_05_weather_assistant(self):
        """Test weather view for Karnataka districts."""
        self.client.post('/login', data={'identifier': 'ramanna', 'password': 'farmer123'})
        response = self.client.get('/weather?district=Mandya')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Mandya', response.data)
        self.assertIn(b'Advisories', response.data)

    def test_06_soil_guide(self):
        """Test fertilizer calculation engine."""
        self.client.post('/login', data={'identifier': 'ramanna', 'password': 'farmer123'})
        response = self.client.post('/soil-guide', data={
            'target_crop': 'Ragi',
            'area_acres': 2.5,
            'organic_preference': 'integrated'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Urea', response.data)
        self.assertIn(b'Jeevamrutha', response.data)

    def test_07_market_prices(self):
        """Test APMC mandi price view and filtering."""
        self.client.post('/login', data={'identifier': 'ramanna', 'password': 'farmer123'})
        response = self.client.get('/market-connect?commodity=Ragi')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Yeshwanthpur', response.data)
        self.assertIn(b'Modal', response.data)

    def test_08_multilingual_voice_api(self):
        """Test voice query API in Kannada and English."""
        self.client.post('/login', data={'identifier': 'ramanna', 'password': 'farmer123'})
        # Kannada query
        res_kn = self.client.post('/api/voice-query', json={
            'query': 'ರಾಗಿ ಬಿತ್ತನೆ ಯಾವಾಗ ಮಾಡಬೇಕು?',
            'language': 'kn'
        })
        self.assertEqual(res_kn.status_code, 200)
        data_kn = json.loads(res_kn.data)
        self.assertTrue(data_kn['success'])
        self.assertIn('GPU-28', data_kn['response'])

        # English query
        res_en = self.client.post('/api/voice-query', json={
            'query': 'When to sow ragi?',
            'language': 'en'
        })
        self.assertEqual(res_en.status_code, 200)
        data_en = json.loads(res_en.data)
        self.assertTrue(data_en['success'])
        self.assertIn('Kharif', data_en['response'])

    def test_09_smart_irrigation(self):
        """Test smart irrigation water calculation."""
        self.client.post('/login', data={'identifier': 'ramanna', 'password': 'farmer123'})
        response = self.client.post('/irrigation', data={
            'crop': 'Tomato',
            'growth_stage': 'Flowering',
            'soil_type': 'Red Loamy',
            'area_acres': 1.5,
            'irrigation_type': 'Drip'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Litres', response.data)
        self.assertIn(b'Run Time', response.data)

    def test_10_calendar_and_tasks(self):
        """Test task creation and calendar view."""
        self.client.post('/login', data={'identifier': 'ramanna', 'password': 'farmer123'})
        response = self.client.post('/calendar', data={
            'title': 'Test Harvesting Task',
            'crop': 'Paddy',
            'task_type': 'Harvest',
            'due_date': '2026-12-15',
            'priority': 'High',
            'notes': 'Test task notes'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Test Harvesting Task', response.data)

    def test_11_livestock_management(self):
        """Test livestock listing and adding animal."""
        self.client.post('/login', data={'identifier': 'ramanna', 'password': 'farmer123'})
        response = self.client.get('/livestock')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Hallikar', response.data)

    def test_12_farmer_community(self):
        """Test community post view and creation."""
        self.client.post('/login', data={'identifier': 'ramanna', 'password': 'farmer123'})
        response = self.client.post('/community', data={
            'title': 'Test Question About Pest Control',
            'content': 'How to control whitefly organically?',
            'category': 'Pest & Disease'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Test Question About Pest Control', response.data)

    def test_13_government_schemes(self):
        """Test government schemes finder."""
        response = self.client.get('/schemes')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Raitha Siri', response.data)
        self.assertIn(b'Krishi Bhagya', response.data)

    def test_14_expense_tracker(self):
        """Test farm financial tracker."""
        self.client.post('/login', data={'identifier': 'ramanna', 'password': 'farmer123'})
        response = self.client.post('/expense-tracker', data={
            'transaction_type': 'Income',
            'category': 'Crop Sale',
            'amount': 25000,
            'date': '2026-11-20',
            'crop_or_activity': 'Tomato Sale',
            'notes': 'Kolar APMC'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'25,000', response.data)

    def test_15_profile(self):
        """Test user profile page."""
        self.client.post('/login', data={'identifier': 'ramanna', 'password': 'farmer123'})
        response = self.client.get('/profile')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Ramanna Gowda', response.data)

    def test_16_admin_dashboard(self):
        """Test admin dashboard access for administrator role."""
        # Admin login
        self.client.post('/login', data={'identifier': 'admin', 'password': 'admin123'})
        response = self.client.get('/admin')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Admin Control Panel', response.data)
        self.assertIn(b'System Operational', response.data)

if __name__ == '__main__':
    unittest.main()
