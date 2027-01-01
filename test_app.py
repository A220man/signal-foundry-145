"""Minimal test suite for signal-foundry-145 API."""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    """Root endpoint returns expected message."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "signal-foundry-145 API"
    assert "docs" in data


def test_list_designs():
    """List available designs."""
    response = client.get("/api/designs/")
    assert response.status_code == 200
    data = response.json()
    assert data["count"] == 3
    assert set(data["designs"]) == {"ui-shadcn", "antd", "cloudflare"}


def test_get_design_ui_shadcn():
    """Get ui-shadcn design metadata."""
    response = client.get("/api/designs/ui-shadcn")
    assert response.status_code == 200
    data = response.json()
    assert data["metadata"]["name"] == "ui-shadcn"


def test_get_design_nonexistent():
    """Get nonexistent design returns 404."""
    response = client.get("/api/designs/nonexistent")
    assert response.status_code == 404


def test_design_file_endpoint():
    """Design file endpoint returns path info."""
    response = client.get("/api/designs/file/ui-shadcn")
    assert response.status_code == 200
    data = response.json()
    assert data["exists"] is True
    assert "ui-shadcn.md" in data["md_path"]


def test_design_file_nonexistent():
    """Design file endpoint for nonexistent returns 404."""
    response = client.get("/api/designs/file/nonexistent")
    assert response.status_code == 404


def test_files_endpoint_ui_shadcn():
    """Static files endpoint serves ui-shadcn.md content."""
    response = client.get("/files/ui-shadcn.md")
    assert response.status_code == 200
    assert "# DESIGN.md: ui.shadcn" in response.text


def test_files_endpoint_antd():
    """Static files endpoint serves antd.md content."""
    response = client.get("/files/antd.md")
    assert response.status_code == 200
    assert "# DESIGN.md: antd" in response.text


def test_files_endpoint_cloudflare():
    """Static files endpoint serves cloudflare.md content."""
    response = client.get("/files/cloudflare.md")
    assert response.status_code == 200
    assert "# DESIGN.md: cloudflare" in response.text


def test_design_file_content_preview():
    """Design file endpoint returns content preview."""
    from fastapi.testclient import TestClient
    from app.main import app
    client = TestClient(app)

    # Test content preview for ui-shadcn
    response = client.get('/api/designs/file/ui-shadcn')
    assert response.status_code == 200
    data = response.json()
    assert 'content_preview' in data
    assert '# DESIGN.md: ui.shadcn' in data['content_preview']

    # Test content preview for antd
    response = client.get('/api/designs/file/antd')
    assert response.status_code == 200
    data = response.json()
    assert 'content_preview' in data
    assert '# DESIGN.md: antd' in data['content_preview']

    # Test content preview for cloudflare
    response = client.get('/api/designs/file/cloudflare')
    assert response.status_code == 200
    data = response.json()
    assert 'content_preview' in data
    assert '# DESIGN.md: cloudflare' in data['content_preview']


def test_readme_no_broken_links():
    """README.md contains no getdesign.md references."""
    import os
    readme_path = os.path.join(os.path.dirname(__file__), "README.md")
    with open(readme_path) as f:
        content = f.read()
    assert "getdesign.md" not in content
