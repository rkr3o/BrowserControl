"""
Browser input serializers for request data validation.
Handles input validation for browser operations.
"""

from rest_framework import serializers
from constants.constants_and_methods import raise_error


class StartBrowserSerializer(serializers.BaseSerializer):    
    def to_internal_value(self, data):
        browser = data.get("browser")
        url = data.get("url")
        
        if not browser:
            raise_error("Browser parameter is required")
        
        if not url:
            raise_error("URL parameter is required")
        
        return {
            "browser": browser,
            "url": url
        }
    
    def to_representation(self, instance):
        return instance


class StopBrowserSerializer(serializers.BaseSerializer):
    """Serializer for stop browser request."""
    
    def to_internal_value(self, data):
        browser = data.get("browser")
        
        if not browser:
            raise_error("Browser parameter is required")
        
        return {
            "browser": browser
        }
    
    def to_representation(self, instance):
        return instance


class GetActiveTabUrlSerializer(serializers.BaseSerializer):
    """Serializer for get active tab URL request."""
    
    def to_internal_value(self, data):
        browser = data.get("browser")
        
        if not browser:
            raise_error("Browser parameter is required")
        
        return {
            "browser": browser
        }
    
    def to_representation(self, instance):
        return instance


class CleanupBrowserSerializer(serializers.BaseSerializer):
    """Serializer for cleanup browser request."""
    
    def to_internal_value(self, data):
        browser = data.get("browser")
        
        if not browser:
            raise_error("Browser parameter is required")
        
        return {
            "browser": browser
        }
    
    def to_representation(self, instance):
        return instance


class BrowserStatusSerializer(serializers.BaseSerializer):
    """Serializer for browser status request."""
    
    def to_internal_value(self, data):
        browser = data.get("browser")
        
        if not browser:
            raise_error("Browser parameter is required")
        
        return {
            "browser": browser
        }
    
    def to_representation(self, instance):
        return instance
