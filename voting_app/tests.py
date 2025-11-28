from django.test import TestCase, Client
from django.contrib.auth.models import User
from .models import Candidate, Vote

class VotingAppTests(TestCase):
    def setUp(self):
        """Set up test environment with sample user and candidates."""
        self.client = Client()
        self.user = User.objects.create_user(username="testuser", password="testpass123")

        self.candidate1 = Candidate.objects.create(name="Alice Johnson", party="Party A")
        self.candidate2 = Candidate.objects.create(name="Bob Smith", party="Party B")

    def test_index_page_loads(self):
        """Ensure index page loads correctly."""
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Online Voting System")

    def test_register_user(self):
        """Test user registration flow."""
        response = self.client.post("/register/", {
            "username": "newuser",
            "password1": "StrongPass123!",
            "password2": "StrongPass123!"
        })
        self.assertEqual(response.status_code, 302)  # Redirect after register
        self.assertTrue(User.objects.filter(username="newuser").exists())

    def test_login(self):
        """Test user login."""
        login = self.client.login(username="testuser", password="testpass123")
        self.assertTrue(login)

    def test_vote_page_requires_login(self):
        """Ensure vote page redirects if not logged in."""
        response = self.client.get("/vote/")
        self.assertEqual(response.status_code, 302)
        # Use the Location header or fallback to response.url if available
        self.assertIn("/login/", response.get("Location", getattr(response, "url", "")))

    def test_vote_submission(self):
        """Test a logged-in user can submit a vote."""
        self.client.login(username="testuser", password="testpass123")

        response = self.client.post("/vote/", {"candidate": self.candidate1.id})
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Vote.objects.filter(user=self.user, candidate=self.candidate1).exists())

    def test_results_page(self):
        """Ensure results page loads correctly."""
        self.client.login(username="testuser", password="testpass123")
        response = self.client.get("/results/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Results")

    def test_double_voting_prevention(self):
        """Ensure a user cannot vote twice."""
        self.client.login(username="testuser", password="testpass123")

        # First vote
        self.client.post("/vote/", {"candidate": self.candidate1.id})

        # Second vote attempt
        response = self.client.post("/vote/", {"candidate": self.candidate2.id})
        self.assertContains(response, "You have already voted")
        self.assertEqual(Vote.objects.filter(user=self.user).count(), 1)
