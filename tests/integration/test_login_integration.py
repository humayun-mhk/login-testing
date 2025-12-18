import pytest
from src.auth import LoginManager, UserDatabase, InvalidCredentialsError

class TestLoginIntegration:
    """Integration tests for complete login workflow"""
    
    @pytest.fixture
    def setup(self):
        self.db = UserDatabase()
        self.login_manager = LoginManager(self.db)
    
    def test_complete_login_workflow(self, setup):
        """Test complete login workflow from start to finish"""
        # Step 1: Validate credentials exist
        assert self.db.user_exists('john_doe')
        
        # Step 2: Attempt login
        result = self.login_manager.login('john_doe', 'SecurePass123!')
        
        # Step 3: Verify result
        assert result['success'] is True
        assert result['user']['username'] == 'john_doe'
    
    def test_failed_login_affects_system_state(self, setup):
        """Test that failed login affects user's account state"""
        initial_attempts = self.db.users['john_doe']['failed_attempts']
        
        with pytest.raises(InvalidCredentialsError):
            self.login_manager.login('john_doe', 'WrongPassword123!')
        
        # Verify state changed
        assert self.db.users['john_doe']['failed_attempts'] > initial_attempts
    
    def test_recovery_flow_after_failed_login(self, setup):
        """Test that user can recover and login successfully after a failed attempt"""
        # First: fail
        with pytest.raises(InvalidCredentialsError):
            self.login_manager.login('john_doe', 'WrongPassword123!')
        
        # Second: succeed with correct password
        result = self.login_manager.login('john_doe', 'SecurePass123!')
        
        # Verify recovery
        assert result['success'] is True
        assert self.db.users['john_doe']['failed_attempts'] == 0