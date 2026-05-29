#!/usr/bin/env python3
"""
Snapify Python Client — Unofficial wrapper for snapify.dev API
"""
import requests
from typing import Optional, Dict, Any, BinaryIO
from pathlib import Path


class Snapify:
    """Snapify screenshot API client."""

    def __init__(self, api_key: str, base_url: str = "https://snapify.dev"):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self._session = requests.Session()
        self._session.headers.update({"X-API-Key": api_key})

    # ─── Screenshots ──────────────────────────────────────────────────────

    def screenshot(self, url: str, *, full_page: bool = False,
                   mobile: bool = False, width: int = 1280, height: int = 720,
                   delay: int = 0, image_format: str = "png",
                   quality: int = 90) -> bytes:
        """Capture a screenshot of a URL.

        Args:
            url: Website URL to capture.
            full_page: Capture the entire scrollable page.
            mobile: Emulate mobile viewport.
            width: Viewport width (320-3840).
            height: Viewport height (240-2160).
            delay: Milliseconds to wait before capture (0-10000).
            image_format: Output format — "png", "jpeg", or "webp".
            quality: Image quality (10-100).

        Returns:
            Raw image bytes.
        """
        params = {
            "url": url,
            "full_page": str(full_page).lower(),
            "mobile": str(mobile).lower(),
            "width": width,
            "height": height,
            "delay": delay,
            "image_format": image_format,
            "quality": quality,
        }
        resp = self._session.get(f"{self.base_url}/v1/screenshot",
                                 params=params)
        resp.raise_for_status()
        return resp.content

    def screenshot_post(self, payload: dict) -> bytes:
        """Capture a screenshot using POST with full JSON payload.

        Args:
            payload: Dict with keys like url, full_page, mobile, etc.

        Returns:
            Raw image bytes.
        """
        resp = self._session.post(f"{self.base_url}/v1/screenshot",
                                  json=payload)
        resp.raise_for_status()
        return resp.content

    def save(self, url: str, output: str = "screenshot.png", **kwargs) -> str:
        """Capture and save a screenshot to a file.

        Args:
            url: Website URL to capture.
            output: Output file path.
            **kwargs: Passed to screenshot().

        Returns:
            Path to saved file.
        """
        data = self.screenshot(url, **kwargs)
        path = Path(output)
        path.write_bytes(data)
        return str(path.resolve())

    # ─── Account ──────────────────────────────────────────────────────────

    def usage(self) -> Dict[str, Any]:
        """Get current API usage and quota info."""
        resp = self._session.get(f"{self.base_url}/v1/usage")
        resp.raise_for_status()
        return resp.json()

    def health(self) -> Dict[str, Any]:
        """Check API health."""
        resp = self._session.get(f"{self.base_url}/health")
        resp.raise_for_status()
        return resp.json()

    @staticmethod
    def register(email: str, base_url: str = "https://snapify.dev") -> "Snapify":
        """Register for a free API key and return a Snapify client.

        Args:
            email: Your email address.
            base_url: API base URL.

        Returns:
            Snapify client with the new key.
        """
        resp = requests.get(f"{base_url.rstrip('/')}/v1/register",
                            params={"email": email})
        resp.raise_for_status()
        data = resp.json()
        return Snapify(api_key=data["api_key"], base_url=base_url)


# ─── Convenience functions ───────────────────────────────────────────

def take_screenshot(url: str, api_key: str, **kwargs) -> bytes:
    """Quick screenshot without instantiating the client."""
    return Snapify(api_key).screenshot(url, **kwargs)


def save_screenshot(url: str, api_key: str, output: str = "screenshot.png",
                    **kwargs) -> str:
    """Quick save without instantiating the client."""
    return Snapify(api_key).save(url, output, **kwargs)
