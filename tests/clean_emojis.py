import re

def clean_file():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # Broad regex for unicode emojis
    emoji_regex = re.compile(
        r'[\U00010000-\U0010ffff]|[\u2600-\u27bf]|[\u2300-\u23ff]|[\u2b50-\u2b55]|[\u203c-\u2049]'
    )

    # 1. Clean specific emoji occurrences in HTML and text
    replacements = [
        # Navigation bar & Brand
        ('🌬️', ''),
        ('⚙️', ''),
        ('⚙', ''),
        ('🔊', ''),
        ('📍', ''),
        ('🎯', ''),
        ('🔍', ''),
        ('⚡', ''),
        ('🏠', ''),
        ('🤖', ''),
        ('🗺️', ''),
        ('🗺', ''),
        ('📅', ''),
        ('⚕️', ''),
        ('⚕', ''),
        ('👥', ''),
        ('🛠️', ''),
        ('🛠', ''),
        ('🔧', ''),
        ('✨', ''),
        ('🚨', ''),
        ('✓', ''),
        ('✅', ''),
        ('✕', '&times;'),
        ('🔴', ''),
        ('🟢', ''),
        ('🔒', ''),
        ('📲', ''),
        ('🔔', ''),
        ('📋', ''),
        ('📊', ''),
        ('🏥', ''),
        ('🏡', ''),
        ('🏘️', ''),
        ('🏘', ''),
        ('🚇', ''),
        ('🚗', ''),
        ('🛵', ''),
        ('🚲', ''),
        ('🚶', ''),
        ('🌱', ''),
        ('🌿', ''),
        ('🍃', ''),
        ('🌵', ''),
        ('💧', ''),
        ('🫖', ''),
        ('🫚', ''),
        ('🧄', ''),
        ('🫐', ''),
        ('🥕', ''),
        ('🥗', ''),
        ('💊', ''),
        ('😷', ''),
        ('🚫', ''),
        ('🏗️', ''),
        ('🏗', ''),
        ('🏫', ''),
        ('🕐', ''),
        ('⚠️', 'Warning:'),
        ('⚠', 'Warning:'),
        ('🛡️', ''),
        ('🛡', ''),
        ('📷', '')
    ]

    for em, rep in replacements:
        content = content.replace(em, rep)

    # Strip any remaining emojis
    content = emoji_regex.sub('', content)

    # Clean double spaces caused by emoji removal
    content = re.sub(r' +', ' ', content)
    content = content.replace(' >', '>').replace('< ', '<')

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)

    print("Emoji cleaning complete.")

if __name__ == '__main__':
    clean_file()
