import httpx
import pytest

from app import checker


@pytest.mark.parametrize(
    "code, expected",
    [(200, "UP"), (301, "UP"), (399, "UP"), (404, "DOWN"), (500, "DOWN")]
)
def test_status_depends_on_code(monkeypatch, code, expected):
    def fake_get(url, timeout):
        return httpx.Response(code)

    monkeypatch.setattr(httpx, "get", fake_get)
    result = checker.check_site("https://example.com")

    assert result.status == expected
    assert result.code == code


def test_connection_error_is_down(monkeypatch):
    def fake_get(url, timeout):
        raise httpx.ConnectError("no such host")

    monkeypatch.setattr(httpx, "get", fake_get)
    result = checker.check_site("https://example.com")

    assert result.status == "DOWN"
    assert result.code == 0

def test_load_sites_skips_empty_lines(tmp_path):
    file = tmp_path / "sites.txt"
    file.write_text("https://a.com\n\n  https://b.com  \n")

    assert checker.load_sites(file) == ["https://a.com", "https://b.com"]
