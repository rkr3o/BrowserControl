from django.urls import include, path
from apps.views.browser_views import (
    StartBrowserView,
    StopBrowserView,
    GetActiveTabUrlView,
    CleanupBrowserView,
    BrowserStatusView
)


browser_urls = [
    path("start/", StartBrowserView.as_view(), name="start-browser"),
    path("stop/", StopBrowserView.as_view(), name="stop-browser"),
    path("geturl/", GetActiveTabUrlView.as_view(), name="get-active-tab-url"),
    path("cleanup/", CleanupBrowserView.as_view(), name="cleanup-browser"),
    path("status/", BrowserStatusView.as_view(), name="browser-status"),
]

urlpatterns = [
    path("browser/", include((browser_urls, "browser"))),
]
