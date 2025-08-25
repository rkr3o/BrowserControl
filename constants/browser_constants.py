"""
Browser control constants for the Django web service.
Defines supported browsers, commands, and file paths for macOS.
"""

# Supported browsers
SUPPORTED_BROWSERS = ['chrome', 'firefox', 'safari']

# Browser application names for macOS
BROWSER_APPS = {
    'chrome': 'Google Chrome',
    'firefox': 'Firefox',
    'safari': 'Safari'
}

# Browser process names for killing processes
BROWSER_PROCESSES = {
    'chrome': ['Google Chrome', 'chromedriver'],
    'firefox': ['firefox', 'firefox-bin'],
    'safari': ['Safari', 'WebKit']
}

# Browser data directories for cleanup
BROWSER_DATA_PATHS = {
    'chrome': [
        '~/Library/Application Support/Google/Chrome/Default/Cookies',
        '~/Library/Application Support/Google/Chrome/Default/Cache',
        '~/Library/Application Support/Google/Chrome/Default/History',
        '~/Library/Application Support/Google/Chrome/Default/Web Data',
        '~/Library/Caches/Google/Chrome',
        '~/Library/Application Support/Google/Chrome/Default/Session Storage',
        '~/Library/Application Support/Google/Chrome/Default/Local Storage'
    ],
    'firefox': [
        '~/Library/Application Support/Firefox/Profiles',
        '~/Library/Caches/Firefox',
        '~/Library/Application Support/Firefox/Crash Reports'
    ],
    'safari': [
        '~/Library/Safari/History.db',
        '~/Library/Safari/WebpageIcons.db',
        '~/Library/Caches/com.apple.Safari',
        '~/Library/Safari/Downloads.plist'
    ]
}

# AppleScript commands for getting active tab URL
APPLESCRIPT_COMMANDS = {
    'chrome': '''
        tell application "Google Chrome"
            set activeTab to active tab of front window
            return URL of activeTab
        end tell
    ''',
    'firefox': '''
        tell application "Firefox"
            set activeTab to current tab of front window
            return URL of activeTab
        end tell
    ''',
    'safari': '''
        tell application "Safari"
            set activeTab to current tab of front window
            return URL of activeTab
        end tell
    '''
}

# Error messages
ERROR_MESSAGES = {
    'unsupported_browser': 'Unsupported browser. Supported browsers: chrome, firefox, safari',
    'invalid_url': 'Invalid URL provided',
    'browser_not_running': 'Browser is not running',
    'failed_to_start': 'Failed to start browser',
    'failed_to_stop': 'Failed to stop browser',
    'failed_to_get_url': 'Failed to get active tab URL',
    'failed_to_cleanup': 'Failed to cleanup browser data'
}

# Success messages
SUCCESS_MESSAGES = {
    'browser_started': 'Started {browser} with URL: {url}',
    'browser_stopped': 'Stopped {browser} browser',
    'cleanup_completed': 'Cleaned up {browser} browser data'
}
