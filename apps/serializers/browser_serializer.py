"""
Browser control serializers for API responses.
Handles data formatting for browser operations.
"""

from rest_framework import serializers
from constants.constants_and_methods import raise_error


class BrowserStartResponseSerializer(serializers.BaseSerializer):
    """Serializer for browser start response."""
    
    def to_internal_value(self, data):
        # No input data expected for GET, so just return empty dict
        return {}
    
    def to_representation(self, instance):
        # instance will be dict with message, browser, url
        return instance


class BrowserStopResponseSerializer(serializers.BaseSerializer):
    """Serializer for browser stop response."""
    
    def to_internal_value(self, data):
        # No input data expected for GET, so just return empty dict
        return {}
    
    def to_representation(self, instance):
        # instance will be dict with message, killed_pids
        return instance


class BrowserUrlResponseSerializer(serializers.BaseSerializer):
    """Serializer for browser active tab URL response."""
    
    def to_internal_value(self, data):
        # No input data expected for GET, so just return empty dict
        return {}
    
    def to_representation(self, instance):
        # instance will be dict with browser, active_url
        return instance


class BrowserCleanupResponseSerializer(serializers.BaseSerializer):
    """Serializer for browser cleanup response."""
    
    def to_internal_value(self, data):
        # No input data expected for GET, so just return empty dict
        return {}
    
    def to_representation(self, instance):
        # instance will be dict with message, cleaned_items
        return instance


class BrowserStatusResponseSerializer(serializers.BaseSerializer):
    """Serializer for browser status response."""
    
    def to_internal_value(self, data):
        # No input data expected for GET, so just return empty dict
        return {}
    
    def to_representation(self, instance):
        # instance will be dict with browser, is_running
        return instance


class ErrorResponseSerializer(serializers.BaseSerializer):
    """Serializer for error responses."""
    
    def to_internal_value(self, data):
        # No input data expected for GET, so just return empty dict
        return {}
    
    def to_representation(self, instance):
        # instance will be dict with error message
        return instance


class SuccessResponseSerializer(serializers.BaseSerializer):
    """Generic success response serializer."""
    
    def to_internal_value(self, data):
        # No input data expected for GET, so just return empty dict
        return {}
    
    def to_representation(self, instance):
        # instance will be dict with success and data
        return instance
