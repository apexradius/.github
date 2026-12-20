"""Exercise both required navigation links against rendered-link and quoted-example boundaries."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from check_workflow import ROLES

CASES = [
    ('plain', '[go](TARGET)', True),
    ('code-label', '[`entry`](TARGET)', True),
    ('angle-destination', '[go](<TARGET>)', True),
    ('title', '[go](TARGET "Entry")', True),
    ('reference', '[go][entry]\n\n[entry]: TARGET', True),
    ('nested-list', '- Outer\n  - Inner\n    [go](TARGET)', True),
    ('blockquote', '> [go](TARGET)', True),
    ('table', '| Entry |\n| --- |\n| [go](TARGET) |', True),
    ('after-code-comment', '```\n<!--\n```\n[go](TARGET)', True),
    ('inline-comment-text', '`<!--`\n\n[go](TARGET)', True),
    ('inline-code', '`[go](TARGET)`', False),
    ('double-inline', '``[go](TARGET)``', False),
    ('backtick-fence', '```md\n[go](TARGET)\n```', False),
    ('tilde-fence', '~~~md\n[go](TARGET)\n~~~', False),
    ('long-fence', '````md\n```\n[go](TARGET)\n````', False),
    ('unclosed-fence', '~~~\n[go](TARGET)', False),
    ('indented-code', '    [go](TARGET)', False),
    ('tabbed-code', '\t[go](TARGET)', False),
    ('quote-fence', '> ~~~\n> [go](TARGET)\n> ~~~', False),
    ('list-fence', '- Item\n\n  ~~~\n  [go](TARGET)\n  ~~~', False),
    ('thematic-break', '- - -\n\n    [go](TARGET)', False),
    ('comment', '<!-- [go](TARGET) -->', False),
    ('unclosed-comment', '<!--\n[go](TARGET)', False),
    ('image', '![go](TARGET)', False),
    ('escaped-link', r'\[go](TARGET)', False),
]

class NavigationContract(unittest.TestCase):
    def exercise(self, filename, target):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root/'docs/workflow').mkdir(parents=True)
            for name in ['README.md', 'prompt.md', 'INDEX.md'] + [f'docs/workflow/{role}.md' for role in ROLES]:
                (root/name).write_text('# Context\n')
            (root/'prompt.md').write_text('[go](INDEX.md)\n')
            (root/'README.md').write_text('[go](prompt.md)\n')
            for label, body, accepted in CASES:
                with self.subTest(filename=filename, case=label):
                    (root/filename).write_text(body.replace('TARGET', target))
                    result = subprocess.run([sys.executable, str(Path(__file__).with_name('check_workflow.py')), str(root)], capture_output=True, text=True)
                    self.assertEqual(accepted, result.returncode == 0, result.stdout+result.stderr)
                    if not accepted:
                        expected = 'missing navigation edge' if filename == 'prompt.md' else 'root README must link'
                        self.assertIn(expected, result.stdout)
    def test_prompt_public_cli(self):
        self.exercise('prompt.md', 'INDEX.md')
    def test_readme_public_cli(self):
        self.exercise('README.md', 'prompt.md')

if __name__ == '__main__':
    unittest.main()
