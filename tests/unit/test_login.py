import pytest
from src.auth import (
    LoginManager, UserDatabase, InvalidCredentialsError,
    UserNotFoundError, AccountLockedError
)

class TestLoginPositive:
    """Positive test cases for login functionality"""
    
    @pytest.fixture
    def setup(self):
        self.db = UserDatabase()
        self.login_manager = LoginManager(self.db)
    
    def test_login_success_with_valid_credentials(self, setup):
        """TC001: Verify successful login with valid username and password"""
        result = self.login_manager.login('john_doe', 'SecurePass123!')
        
        assert result['success'] is True
        assert result['user']['username'] == 'john_doe'
        assert 'john@example.com' in result['user']['email']
        assert 'login_time' in result['user']
    
    def test_login_returns_welcome_message(self, setup):
        """TC002: Verify welcome message is displayed after successful login"""
        result = self.login_manager.login('john_doe', 'SecurePass123!')
        
        assert 'Welcome' in result['message']
        assert 'john_doe' in result['message']
    
    def test_login_resets_failed_attempts_after_success(self, setup):
        """TC003: Verify failed attempts counter is reset on successful login"""
        # Set failed attempts
        self.db.users['john_doe']['failed_attempts'] = 2
        
        # Successful login
        self.login_manager.login('john_doe', 'SecurePass123!')
        
        # Check reset
        assert self.db.users['john_doe']['failed_attempts'] == 0
    
    def test_login_preserves_user_email(self, setup):
        """TC004: Verify user email is correctly returned on login"""
        result = self.login_manager.login('john_doe', 'SecurePass123!')
        
        assert result['user']['email'] == 'john@example.com'
        assert '@' in result['user']['email']

class TestLoginNegative:
    """Negative test cases for login functionality"""
    
    @pytest.fixture
    def setup(self):
        self.db = UserDatabase()
        self.login_manager = LoginManager(self.db)
    
    def test_login_fails_with_invalid_password(self, setup):
        """TC005: Verify login fails with incorrect password"""
        with pytest.raises(InvalidCredentialsError) as exc_info:
            self.login_manager.login('john_doe', 'WrongPassword123!')
        
        assert 'Invalid password' in str(exc_info.value)
    
    def test_login_fails_with_nonexistent_user(self, setup):
        """TC006: Verify login fails when user doesn't exist"""
        with pytest.raises(UserNotFoundError) as exc_info:
            self.login_manager.login('nonexistent_user', 'SecurePass123!')
        
        assert 'not found' in str(exc_info.value)

class TestPasswordValidation:
    """Test password validation rules"""
    
    @pytest.fixture
    def setup(self):
        self.db = UserDatabase()
        self.login_manager = LoginManager(self.db)
    
    def test_password_cannot_be_empty(self, setup):
        """Test empty password validation"""
        with pytest.raises(InvalidCredentialsError):
            self.login_manager.validate_password("")
    
    def test_password_minimum_length_requirement(self, setup):
        """Test password minimum length"""
        with pytest.raises(InvalidCredentialsError):
            self.login_manager.validate_password("Short1!")

class TestUsernameValidation:
    """Test username validation rules"""
    
    @pytest.fixture
    def setup(self):
        self.db = UserDatabase()
        self.login_manager = LoginManager(self.db)
    
    def test_username_cannot_be_empty(self, setup):
        """Test empty username validation"""
        with pytest.raises(InvalidCredentialsError):
            self.login_manager.validate_username("")
    
    def test_username_minimum_length_requirement(self, setup):
        """Test username minimum length"""
        with pytest.raises(InvalidCredentialsError):
            self.login_manager.validate_username("ab")

class TestAccountLocking:
    """Test account locking mechanism"""
    
    @pytest.fixture
    def setup(self):
        self.db = UserDatabase()
        self.login_manager = LoginManager(self.db)
    
    def test_account_locks_after_three_failed_attempts(self, setup):
        """Test that account locks after 3 failed login attempts"""
        # First attempt
        with pytest.raises(InvalidCredentialsError):
            self.login_manager.login('john_doe', 'WrongPass1!')
        
        # Second attempt
        with pytest.raises(InvalidCredentialsError):
            self.login_manager.login('john_doe', 'WrongPass2!')
        
        # Third attempt
        with pytest.raises(InvalidCredentialsError):
            self.login_manager.login('john_doe', 'WrongPass3!')
        
        # Verify account is locked
        assert self.db.users['john_doe']['locked'] is True
    
    def test_locked_account_cannot_login(self, setup):
        """Test that locked account cannot login even with correct password"""
        self.db.lock_account('john_doe')
        
        with pytest.raises(AccountLockedError):
            self.login_manager.login('john_doe', 'SecurePass123!')