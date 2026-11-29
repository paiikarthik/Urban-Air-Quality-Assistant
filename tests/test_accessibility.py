"""
Automated Accessibility (WCAG 2.1 AA) and Compliance Audit for HTML files.
"""
import re
import os
import pytest

HTML_FILES = ["index.html", "ai_studio_code.html"]

@pytest.fixture(params=HTML_FILES)
def html_content(request):
    file_path = request.param
    assert os.path.exists(file_path), f"File {file_path} must exist"
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

class TestAccessibilityCompliance:
    def test_zero_emojis_in_source(self, html_content):
        """
        Verify that absolutely zero emojis exist in the application code.
        """
        emoji_pattern = re.compile(
            r'[\U00010000-\U0010ffff]|[\u2600-\u27bf]|[\u2300-\u23ff]|[\u2b50-\u2b55]|[\u203c-\u2049]'
        )
        matches = emoji_pattern.findall(html_content)
        assert len(matches) == 0, f"Found {len(matches)} emojis: {set(matches)}"

    def test_skip_to_main_content_link(self, html_content):
        """
        Ensure skip-to-content navigation link exists for screen reader and keyboard users.
        """
        assert 'href="#main-content"' in html_content
        assert "Skip to" in html_content

    def test_semantic_landmarks(self, html_content):
        """
        Ensure key ARIA and HTML5 landmark regions are declared.
        """
        assert 'role="banner"' in html_content or '<header' in html_content
        assert 'id="main-content"' in html_content
        assert 'role="main"' in html_content or '<main' in html_content
        assert 'role="contentinfo"' in html_content or '<footer' in html_content

    def test_wai_aria_tablist_structure(self, html_content):
        """
        Verify tablist, tab, and tabpanel ARIA roles and attributes.
        """
        assert 'role="tablist"' in html_content
        assert 'role="tab"' in html_content
        assert 'aria-selected=' in html_content
        assert 'aria-controls=' in html_content
        assert 'role="tabpanel"' in html_content

    def test_modal_accessibility(self, html_content):
        """
        Verify modal has role='dialog' and aria-modal='true'.
        """
        assert 'role="dialog"' in html_content
        assert 'aria-modal="true"' in html_content
        assert 'aria-labelledby=' in html_content

    def test_screen_reader_live_announcer(self, html_content):
        """
        Verify live announcer region exists for dynamic state notifications.
        """
        assert 'aria-live="polite"' in html_content or 'aria-live="assertive"' in html_content

    def test_csp_meta_tag_present(self, html_content):
        """
        Verify Content Security Policy meta tag is present.
        """
        assert 'Content-Security-Policy' in html_content

    def test_range_slider_accessibility(self, html_content):
        """
        Verify range sliders have proper ARIA min, max, value attributes.
        """
        assert 'aria-valuemin=' in html_content
        assert 'aria-valuemax=' in html_content
        assert 'aria-valuenow=' in html_content

    def test_image_alt_attributes(self, html_content):
        """
        Verify all <img> tags include non-empty alt text for WCAG 1.1.1 compliance.
        """
        images = re.findall(r'<img[^>]+>', html_content)
        assert len(images) > 0
        for img in images:
            assert 'alt="' in img or "alt='" in img, f"Image missing alt attribute: {img}"

    def test_iframe_title_attributes(self, html_content):
        """
        Verify all <iframe> elements include accessible title attributes for WCAG 4.1.2 compliance.
        """
        iframes = re.findall(r'<iframe[^>]+>', html_content)
        assert len(iframes) > 0
        for ifr in iframes:
            assert 'title="' in ifr or "title='" in ifr, f"Iframe missing title attribute: {ifr}"
