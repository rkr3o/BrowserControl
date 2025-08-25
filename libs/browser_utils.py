"""
Browser utility functions for the Django web service.
Handles browser operations like starting, stopping, getting URLs, and cleanup.
"""

import subprocess
import os
import shutil
from urllib.parse import urlparse
from constants.browser_constants import (
    SUPPORTED_BROWSERS,
    BROWSER_APPS,
    BROWSER_PROCESSES,
    BROWSER_DATA_PATHS,
    APPLESCRIPT_COMMANDS,
    ERROR_MESSAGES
)


def validate_browser(browser):
    """Validate if the browser is supported."""
    if browser.lower() not in SUPPORTED_BROWSERS:
        raise ValueError(ERROR_MESSAGES['unsupported_browser'])
    return browser.lower()


def validate_url(url):
    """Validate if the URL is properly formatted."""
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        raise ValueError(ERROR_MESSAGES['invalid_url'])


def start_browser(browser, url):
    """
    Start a browser with the specified URL.
    
    Args:
        browser (str): Browser name (chrome, firefox, safari)
        url (str): URL to open
        
    Returns:
        dict: Result with message and browser info
    """
    try:
        browser = validate_browser(browser)
        validate_url(url)
        
        app_name = BROWSER_APPS[browser]
        command = ['open', '-a', app_name, url]
        
        result = subprocess.run(command, capture_output=True, text=True)
        
        if result.returncode == 0:
            return {
                'message': f"Started {browser} with URL: {url}",
                'browser': browser,
                'url': url
            }
        else:
            raise Exception(f"Failed to start {browser}: {result.stderr}")
            
    except Exception as e:
        raise Exception(f"Failed to start browser: {str(e)}")


def stop_browser(browser):
    """
    Stop a running browser by killing its processes.
    
    Args:
        browser (str): Browser name (chrome, firefox, safari)
        
    Returns:
        dict: Result with message and killed PIDs
    """
    try:
        browser = validate_browser(browser)
        killed_pids = []
        
        # Get process names for the browser
        process_names = BROWSER_PROCESSES[browser]
        
        for process_name in process_names:
            # Find and kill processes
            try:
                # Find PIDs
                find_cmd = ['pgrep', '-f', process_name]
                result = subprocess.run(find_cmd, capture_output=True, text=True)
                
                if result.returncode == 0:
                    pids = result.stdout.strip().split('\n')
                    for pid in pids:
                        if pid:
                            # Kill the process
                            kill_cmd = ['kill', '-9', pid]
                            subprocess.run(kill_cmd, capture_output=True)
                            killed_pids.append(int(pid))
            except Exception:
                continue
        
        return {
            'message': f"Stopped {browser} browser",
            'killed_pids': killed_pids
        }
        
    except Exception as e:
        raise Exception(f"Failed to stop browser: {str(e)}")


def get_active_tab_url(browser):
    """
    Get the URL of the active tab in the specified browser.
    
    Args:
        browser (str): Browser name (chrome, firefox, safari)
        
    Returns:
        dict: Result with browser name and active URL
    """
    try:
        browser = validate_browser(browser)
        
        # Get AppleScript command for the browser
        script = APPLESCRIPT_COMMANDS[browser]
        
        # Execute AppleScript
        result = subprocess.run(['osascript', '-e', script], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            url = result.stdout.strip()
            if url:
                return {
                    'browser': browser,
                    'active_url': url
                }
            else:
                raise Exception(ERROR_MESSAGES['browser_not_running'])
        else:
            raise Exception(f"AppleScript error: {result.stderr}")
            
    except Exception as e:
        raise Exception(f"Failed to get active tab URL: {str(e)}")


def cleanup_browser_data(browser):
    """
    Clean up browser data (cache, history, cookies, etc.).
    
    Args:
        browser (str): Browser name (chrome, firefox, safari)
        
    Returns:
        dict: Result with message and cleaned items
    """
    try:
        browser = validate_browser(browser)
        cleaned_items = []
        
        # Get data paths for the browser
        data_paths = BROWSER_DATA_PATHS[browser]
        
        for path in data_paths:
            # Expand user path
            expanded_path = os.path.expanduser(path)
            
            try:
                if os.path.isfile(expanded_path):
                    os.remove(expanded_path)
                    cleaned_items.append(f"File: {expanded_path}")
                elif os.path.isdir(expanded_path):
                    shutil.rmtree(expanded_path)
                    cleaned_items.append(f"Directory: {expanded_path}")
            except Exception:
                # Skip if file/directory doesn't exist or can't be removed
                continue
        
        return {
            'message': f"Cleaned up {browser} browser data",
            'cleaned_items': cleaned_items
        }
        
    except Exception as e:
        raise Exception(f"Failed to cleanup browser data: {str(e)}")


def is_browser_running(browser):
    """
    Check if a browser is currently running.
    
    Args:
        browser (str): Browser name (chrome, firefox, safari)
        
    Returns:
        bool: True if browser is running, False otherwise
    """
    try:
        browser = validate_browser(browser)
        process_names = BROWSER_PROCESSES[browser]
        
        for process_name in process_names:
            result = subprocess.run(['pgrep', '-f', process_name], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                return True
        
        return False
        
    except Exception:
        return False
