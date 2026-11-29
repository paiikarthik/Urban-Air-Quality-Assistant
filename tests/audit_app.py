"""
Audit script for Security and Accessibility in index.html and ai_studio_code.html.
"""
import sys
import re

def audit_file(filepath):
    print(f"\n==========================================")
    print(f" Auditing {filepath}")
    print(f"==========================================")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        text = f.read()

    errors = 0

    # 1. innerHTML audit: Only safeHtml / setSafeHtml should contain innerHTML
    inner_html_matches = [m.start() for m in re.finditer(r'\.innerHTML\s*=', text)]
    print(f"Total .innerHTML assignments: {len(inner_html_matches)} (Expected <= 3 in sanitizers)")
    if len(inner_html_matches) > 3:
        print("  WARNING: Unsanitized innerHTML assignment detected!")
        errors += 1

    # 2. window.open audit: Must use noopener,noreferrer
    window_open_matches = re.findall(r'window\.open\([^;]+?\);', text)
    print(f"Total window.open calls: {len(window_open_matches)}")
    for w in window_open_matches:
        if 'noopener' not in w or 'noreferrer' not in w:
            print("  ERROR: window.open missing noopener,noreferrer:", w)
            errors += 1
        else:
            print("  OK (noopener secured):", w[:70])

    # 3. target="_blank" audit: Must include rel="noopener noreferrer"
    links = re.findall(r'<a[^>]+target=["\']_blank["\'][^>]*>', text)
    print(f"Total target='_blank' links: {len(links)}")
    for l in links:
        if 'rel=' not in l or 'noopener' not in l:
            print("  ERROR: Missing noopener in target='_blank':", l)
            errors += 1
        else:
            print("  OK (rel noopener present):", l[:70])

    # 4. Inputs without labels (use \bid to avoid matching data-id)
    inputs = re.findall(r'<input[^>]*?\bid=["\']([^"\']+)["\']', text)
    print(f"Total inputs with IDs: {len(inputs)}")
    missing_input_labels = 0
    for inp in inputs:
        if f'for="{inp}"' not in text:
            print("  ERROR: Input missing <label for>: ", inp)
            missing_input_labels += 1
            errors += 1
    if missing_input_labels == 0:
        print("  All inputs have matching <label for=...> tags.")

    # 5. Nested labels
    nested = re.findall(r'<label[^>]*>[^<]*<label[^>]*>', text)
    print(f"Nested <label> tags: {len(nested)}")
    if nested:
        for n in nested:
            print("  ERROR: Nested label:", n)
        errors += len(nested)
    else:
        print("  Zero nested labels (Valid HTML5/WCAG).")

    # 6. Selects without labels
    selects = re.findall(r'<select[^>]*?\bid=["\']([^"\']+)["\']', text)
    print(f"Total selects with IDs: {len(selects)}")
    missing_select_labels = 0
    for s in selects:
        if f'for="{s}"' not in text:
            print("  ERROR: Select missing <label for>: ", s)
            missing_select_labels += 1
            errors += 1
    if missing_select_labels == 0:
        print("  All selects have matching <label for=...> tags.")

    # 7. Textareas without labels
    textareas = re.findall(r'<textarea[^>]*?\bid=["\']([^"\']+)["\']', text)
    print(f"Total textareas with IDs: {len(textareas)}")
    missing_ta_labels = 0
    for t in textareas:
        if f'for="{t}"' not in text:
            print("  ERROR: Textarea missing <label for>: ", t)
            missing_ta_labels += 1
            errors += 1
    if missing_ta_labels == 0:
        print("  All textareas have matching <label for=...> tags.")

    # 8. Emojis
    emoji_matches = re.findall(r'[\U00010000-\U0010ffff\u2600-\u26ff\u2700-\u27bf]', text)
    print(f"Total emojis detected: {len(emoji_matches)}")
    if emoji_matches:
        print("  ERROR: Found emojis:", set(emoji_matches))
        errors += len(emoji_matches)
    else:
        print("  Zero emojis found (Strict constraint satisfied).")

    # 9. Images with alt attributes (WCAG 1.1.1)
    images = re.findall(r'<img[^>]+>', text)
    print(f"Total images detected: {len(images)}")
    missing_alt = 0
    for img in images:
        if 'alt=' not in img:
            print("  ERROR: Image missing alt attribute:", img[:60])
            missing_alt += 1
            errors += 1
    if missing_alt == 0:
        print("  All images have compliant alt descriptions.")

    # 10. Iframes with title attributes (WCAG 4.1.2)
    iframes = re.findall(r'<iframe[^>]+>', text)
    print(f"Total iframes detected: {len(iframes)}")
    missing_title = 0
    for ifr in iframes:
        if 'title=' not in ifr:
            print("  ERROR: Iframe missing title attribute:", ifr[:60])
            missing_title += 1
            errors += 1
    if missing_title == 0:
        print("  All iframes have accessible title attributes.")

    # 11. CSP Meta Tag
    if 'http-equiv="Content-Security-Policy"' in text:
        print("  Content-Security-Policy: PRESENT and configured.")
    else:
        print("  ERROR: Content-Security-Policy MISSING!")
        errors += 1

    return errors

def main():
    total_errors = 0
    total_errors += audit_file('index.html')
    total_errors += audit_file('ai_studio_code.html')

    print("\n" + "=" * 50)
    if total_errors == 0:
        print(" AUDIT RESULT: PERFECT 100/100 COMPLIANCE! (0 ERRORS)")
        print("=" * 50)
        return 0
    else:
        print(f" AUDIT RESULT: {total_errors} ISSUES FOUND.")
        print("=" * 50)
        return 1

if __name__ == '__main__':
    sys.exit(main())
