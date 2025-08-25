"""
Browser control controller for handling browser operations.
Contains business logic for browser start, stop, URL retrieval, and cleanup.
"""

from libs.browser_utils import (
    start_browser,
    stop_browser,
    get_active_tab_url,
    cleanup_browser_data,
    is_browser_running
)
from libs.api_exception import CustomError


class StartBrowserController:    
    def __init__(self, data=None):
        self.data = data or {}
        self.browser = self.data.get("browser")
        self.url = self.data.get("url")
        self.result = {}
    
    def __call__(self):
        try:
            result = start_browser(self.browser, self.url)
            self.result = result
        except Exception as e:
            self.result = {"error": str(e)}


class StopBrowserController:
    """Controller for stopping a browser."""
    
    def __init__(self, data=None):
        self.data = data or {}
        self.browser = self.data.get("browser")
        self.result = {}
    
    def __call__(self):
        try:
            result = stop_browser(self.browser)
            self.result = result
        except Exception as e:
            self.result = {"error": str(e)}


class GetActiveTabUrlController:
    """Controller for getting active tab URL."""
    
    def __init__(self, data=None):
        self.data = data or {}
        self.browser = self.data.get("browser")
        self.result = {}
    
    def __call__(self):
        try:
            result = get_active_tab_url(self.browser)
            self.result = result
        except Exception as e:
            self.result = {"error": str(e)}


class CleanupBrowserController:
    """Controller for cleaning up browser data."""
    
    def __init__(self, data=None):
        self.data = data or {}
        self.browser = self.data.get("browser")
        self.result = {}
    
    def __call__(self):
        try:
            result = cleanup_browser_data(self.browser)
            self.result = result
        except Exception as e:
            self.result = {"error": str(e)}


class BrowserStatusController:
    """Controller for getting browser status."""
    
    def __init__(self, data=None):
        self.data = data or {}
        self.browser = self.data.get("browser")
        self.result = {}
    
    def __call__(self):
        try:
            is_running = is_browser_running(self.browser)
            self.result = {
                'browser': self.browser,
                'is_running': is_running
            }
        except Exception as e:
            self.result = {"error": str(e)}
