/**
 * VayuMitra Accessibility Module (WCAG 2.1 Level AA)
 * Implements keyboard tab switching, screen-reader live announcements, and focus management.
 */

export function initAccessibleTabs(tablistSelector = '[role="tablist"]', tabSelector = '[role="tab"]', panelSelector = '[role="tabpanel"]') {
  const tablist = document.querySelector(tablistSelector);
  if (!tablist) return;

  const tabs = Array.from(tablist.querySelectorAll(tabSelector));
  const panels = Array.from(document.querySelectorAll(panelSelector));

  tabs.forEach((tab, index) => {
    tab.addEventListener('keydown', (e) => {
      let targetIndex = null;
      if (e.key === 'ArrowRight') {
        targetIndex = (index + 1) % tabs.length;
      } else if (e.key === 'ArrowLeft') {
        targetIndex = (index - 1 + tabs.length) % tabs.length;
      } else if (e.key === 'Home') {
        targetIndex = 0;
      } else if (e.key === 'End') {
        targetIndex = tabs.length - 1;
      }

      if (targetIndex !== null) {
        e.preventDefault();
        activateTab(tabs[targetIndex], tabs, panels);
        tabs[targetIndex].focus();
      }
    });

    tab.addEventListener('click', () => {
      activateTab(tab, tabs, panels);
    });
  });
}

export function activateTab(selectedTab, allTabs, allPanels) {
  allTabs.forEach(t => {
    t.setAttribute('aria-selected', 'false');
    t.setAttribute('tabindex', '-1');
    t.classList.remove('active');
  });

  selectedTab.setAttribute('aria-selected', 'true');
  selectedTab.setAttribute('tabindex', '0');
  selectedTab.classList.add('active');

  const targetPanelId = selectedTab.getAttribute('aria-controls');
  allPanels.forEach(p => {
    if (p.id === targetPanelId) {
      p.classList.remove('hidden');
      p.classList.add('active');
      p.setAttribute('tabindex', '0');
    } else {
      p.classList.add('hidden');
      p.classList.remove('active');
    }
  });

  announceToScreenReader(`Switched to tab: ${selectedTab.textContent.trim()}`);
}

export function announceToScreenReader(message) {
  let announcer = document.getElementById('sr-announcer');
  if (!announcer) {
    announcer = document.createElement('div');
    announcer.id = 'sr-announcer';
    announcer.className = 'sr-only';
    announcer.setAttribute('role', 'status');
    announcer.setAttribute('aria-live', 'polite');
    announcer.setAttribute('aria-atomic', 'true');
    document.body.appendChild(announcer);
  }
  announcer.textContent = message;
}
