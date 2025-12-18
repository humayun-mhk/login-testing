import re
from datetime import datetime

class LoginError(Exception):
    """Base exception for login errors"""
    pass

class InvalidCredentialsError(LoginError):
    """Raised when credentials are invalid"""
    pass

class UserNotFoundError(LoginError):
    """Raised when user doesn't exist"""
    pass

class AccountLockedError(LoginError):
    """Raised when account is locked"""
    pass

class UserDatabase:
    """Mock database for user storage"""
    def __init__(self):
        self.users = {
            'john_doe': {
                'password': 'SecurePass123!',
                'email': 'john@example.com',
                'locked': False,
                'failed_attempts': 0
            }
        }
    
    def get_user(self, username):
        return self.users.get(username)
    
    def user_exists(self, username):
        return username in self.users
    
    def lock_account(self, username):
        if username in self.users:
            self.users[username]['locked'] = True
    
    def reset_failed_attempts(self, username):
        if username in self.users:
            self.users[username]['failed_attempts'] = 0
    
    def increment_failed_attempts(self, username):
        if username in self.users:
            self.users[username]['failed_attempts'] += 1
            if self.users[username]['failed_attempts'] >= 3:
                self.lock_account(username)

class LoginManager:
    """Manages user authentication"""
    
    def __init__(self, database=None):
        self.database = database or UserDatabase()
        self.max_attempts = 3
    
    def validate_username(self, username):
        """Validate username format and existence"""
        if not username:
            raise InvalidCredentialsError("Username cannot be empty")
        
        if len(username) < 3:
            raise InvalidCredentialsError("Username must be at least 3 characters")
        
        if not self.database.user_exists(username):
            raise UserNotFoundError(f"User '{username}' not found")
        
        return True
    
    def validate_password(self, password):
        """Validate password strength"""
        if not password:
            raise InvalidCredentialsError("Password cannot be empty")
        
        if len(password) < 8:
            raise InvalidCredentialsError("Password must be at least 8 characters")
        
        if not re.search(r'[A-Z]', password):
            raise InvalidCredentialsError("Password must contain uppercase letter")
        
        if not re.search(r'[0-9]', password):
            raise InvalidCredentialsError("Password must contain digit")
        
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            raise InvalidCredentialsError("Password must contain special character")
        
        return True
    
    def login(self, username, password):
        """Authenticate user with username and password"""
        try:
            self.validate_username(username)
            self.validate_password(password)
            
            user = self.database.get_user(username)
            
            if user['locked']:
                raise AccountLockedError(f"Account for '{username}' is locked")
            
            if user['password'] != password:
                self.database.increment_failed_attempts(username)
                raise InvalidCredentialsError("Invalid password")
            
            self.database.reset_failed_attempts(username)
            
            return {
                'success': True,
                'message': f"Welcome {username}!",
                'user': {
                    'username': username,
                    'email': user['email'],
                    'login_time': datetime.now().isoformat()
                }
            }
        
        except (InvalidCredentialsError, UserNotFoundError, AccountLockedError):
            raise
        except Exception as e:
            raise LoginError(f"Unexpected error: {str(e)}")