"""
Browser control views for API endpoints.
Handles HTTP requests for browser operations.
"""

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from apps.controllers.browser_controller import (
    StartBrowserController,
    StopBrowserController,
    GetActiveTabUrlController,
    CleanupBrowserController,
    BrowserStatusController
)
from apps.serializers.browser_input_serializer import (
    StartBrowserSerializer,
    StopBrowserSerializer,
    GetActiveTabUrlSerializer,
    CleanupBrowserSerializer,
    BrowserStatusSerializer
)


class StartBrowserView(APIView):    
    def get(self, request):
        ser = StartBrowserSerializer(data=request.query_params)
        ser.is_valid(raise_exception=True)
        
        instance = StartBrowserController(ser.validated_data)
        instance()
        
        if "error" in instance.result:
            return Response(instance.result, status=status.HTTP_400_BAD_REQUEST)
        
        return Response(instance.result, status=status.HTTP_200_OK)


class StopBrowserView(APIView):
    """View for stopping a browser."""
    
    def get(self, request):
        """Handle GET request to stop browser."""
        ser = StopBrowserSerializer(data=request.query_params)
        ser.is_valid(raise_exception=True)
        
        instance = StopBrowserController(ser.validated_data)
        instance()
        
        if "error" in instance.result:
            return Response(instance.result, status=status.HTTP_400_BAD_REQUEST)
        
        return Response(instance.result, status=status.HTTP_200_OK)


class GetActiveTabUrlView(APIView):
    """View for getting the active tab URL."""
    
    def get(self, request):
        """Handle GET request to get active tab URL."""
        ser = GetActiveTabUrlSerializer(data=request.query_params)
        ser.is_valid(raise_exception=True)
        
        instance = GetActiveTabUrlController(ser.validated_data)
        instance()
        
        if "error" in instance.result:
            return Response(instance.result, status=status.HTTP_400_BAD_REQUEST)
        
        return Response(instance.result, status=status.HTTP_200_OK)


class CleanupBrowserView(APIView):
    """View for cleaning up browser data."""
    
    def get(self, request):
        """Handle GET request to cleanup browser data."""
        ser = CleanupBrowserSerializer(data=request.query_params)
        ser.is_valid(raise_exception=True)
        
        instance = CleanupBrowserController(ser.validated_data)
        instance()
        
        if "error" in instance.result:
            return Response(instance.result, status=status.HTTP_400_BAD_REQUEST)
        
        return Response(instance.result, status=status.HTTP_200_OK)


class BrowserStatusView(APIView):
    """View for getting browser status."""
    
    def get(self, request):
        """Handle GET request to get browser status."""
        ser = BrowserStatusSerializer(data=request.query_params)
        ser.is_valid(raise_exception=True)
        
        instance = BrowserStatusController(ser.validated_data)
        instance()
        
        if "error" in instance.result:
            return Response(instance.result, status=status.HTTP_400_BAD_REQUEST)
        
        return Response(instance.result, status=status.HTTP_200_OK)
