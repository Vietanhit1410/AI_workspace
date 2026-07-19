"""
Logging configuration file
Chứa các config khác nhau cho dev/staging/production
"""

import os

# Base configuration
BASE_CONFIG = {
    'log_dir': 'logs',
    'max_bytes': 10 * 1024 * 1024,  # 10MB
    'backup_count': 5,
    'date_format': '%Y-%m-%d %H:%M:%S',
}

# Development configuration
DEV_CONFIG = {
    **BASE_CONFIG,
    'console_level': 'DEBUG',
    'file_level': 'DEBUG',
    'enable_colors': True,
    'enable_emojis': True,
}

# Production configuration
PROD_CONFIG = {
    **BASE_CONFIG,
    'console_level': 'INFO',
    'file_level': 'DEBUG',
    'enable_colors': False,
    'enable_emojis': False,
    'log_dir': '/var/log/myapp',
}

# Staging configuration
STAGING_CONFIG = {
    **BASE_CONFIG,
    'console_level': 'INFO',
    'file_level': 'DEBUG',
    'enable_colors': True,
    'enable_emojis': False,
}


# Get config based on environment
def get_config():
    """Lấy config dựa trên environment variable"""
    env = os.getenv('ENVIRONMENT', 'development').lower()

    configs = {
        'development': DEV_CONFIG,
        'dev': DEV_CONFIG,
        'production': PROD_CONFIG,
        'prod': PROD_CONFIG,
        'staging': STAGING_CONFIG,
    }

    return configs.get(env, DEV_CONFIG)