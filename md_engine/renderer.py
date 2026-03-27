import re
import html as html_module
import markdown as markdown_module
from pygments.formatters import HtmlFormatter

class MarkdownRenderer:
    def __init__(self):
        self.markdown_module = None
        self.html_formatter_class = None
        self.markdown_css = ''
        self.renderer_ready = False
        self.render_cache = {}
        self.toc_entries = []
        self.ensure_markdown_engine()

    def ensure_markdown_engine(self):
        if self.markdown_module and self.html_formatter_class:
            return
        try:
            self.markdown_module = markdown_module
            self.html_formatter_class = HtmlFormatter
            self.markdown_css = HtmlFormatter(style='default').get_style_defs('.codehilite')
            self.renderer_ready = True
        except Exception as e:
            raise Exception(f'Error loading Markdown engine: {str(e)}')

    @staticmethod
    def _extract_fence_languages(md_text):
        """Extract language names from fenced code blocks in order."""
        return re.findall(r'^```(\w+)', md_text, re.MULTILINE)

    def _process_code_blocks(self, html_content, languages):
        """Add line numbers and language label to code blocks using table layout."""
        block_idx = [0]

        def replace_pre_block(match):
            full_match = match.group(0)

            # Get language from pre-extracted list
            lang = ''
            if block_idx[0] < len(languages):
                lang = languages[block_idx[0]]
            block_idx[0] += 1

            # Extract raw code text for line counting
            code_match = re.search(r'<code[^>]*>(.*?)</code>', full_match, re.DOTALL)
            if code_match:
                raw_code = code_match.group(1)
                raw_code = re.sub(r'<[^>]+>', '', raw_code)
                raw_code = html_module.unescape(raw_code).strip()
            else:
                raw_code = re.sub(r'<[^>]+>', '', full_match)
                raw_code = html_module.unescape(raw_code).strip()

            # Build line numbers
            lines = raw_code.split('\n')
            line_count = len(lines)
            line_nums = '<br/>'.join(str(i) for i in range(1, line_count + 1))

            lang_display = lang.upper() if lang else 'CODE'

            # Table layout for QTextBrowser compatibility
            return f'''<table cellspacing="0" cellpadding="0" style="border: 1px solid #e8e5e0; border-radius: 8px; margin: 12px 0; width: 100%; border-collapse: collapse; background: #f9f8f6;">
<tr>
<td colspan="2" style="padding: 5px 14px; background: #f0efec; border-bottom: 1px solid #e8e5e0; font-size: 12px;">
<span style="color: #9b9a97; font-weight: 600;">{lang_display}</span>
</td>
</tr>
<tr>
<td valign="top" style="padding: 10px 8px; text-align: right; color: #b4b2ad; font-family: Consolas, monospace; font-size: 13px; line-height: 1.6; border-right: 1px solid #e8e5e0; background: #f0efec; white-space: nowrap; width: 1%;">{line_nums}</td>
<td valign="top" style="padding: 10px 14px; font-family: Consolas, monospace; font-size: 13px; line-height: 1.6;">{full_match}</td>
</tr>
</table>'''

        # Replace codehilite-wrapped blocks
        result = re.sub(
            r'<div class="codehilite[^"]*">\s*<pre>.*?</pre>\s*</div>',
            replace_pre_block,
            html_content,
            flags=re.DOTALL
        )

        # Replace remaining standalone <pre> blocks (not already inside our table)
        def replace_if_standalone(m):
            start = m.start()
            prefix = result[max(0, start - 200):start]
            # If we find an unclosed <td before this <pre>, it's already in our table
            last_td = prefix.rfind('<td')
            if last_td >= 0 and '</td>' not in prefix[last_td:]:
                return m.group(0)
            return replace_pre_block(m)

        result = re.sub(
            r'<pre>.*?</pre>',
            replace_if_standalone,
            result,
            flags=re.DOTALL
        )

        return result

    def render_markdown(self, text):
        if text in self.render_cache:
            cached = self.render_cache[text]
            self.toc_entries = cached['toc_entries']
            return cached['html']

        try:
            self.ensure_markdown_engine()

            # Pre-extract languages from fenced code blocks
            languages = self._extract_fence_languages(text)

            renderer = self.markdown_module.Markdown(
                extensions=['fenced_code', 'codehilite', 'toc', 'tables'],
                extension_configs={
                    'codehilite': {
                        'linenums': False,
                        'guess_lang': True,
                        'css_class': 'codehilite',
                    }
                }
            )
            html = renderer.convert(text)
            self.toc_entries = []

            def collect_toc_entries(tokens):
                for token in tokens:
                    self.toc_entries.append({
                        'name': token.get('name', ''),
                        'id': token.get('id', ''),
                        'level': token.get('level', 1),
                    })
                    collect_toc_entries(token.get('children', []))

            collect_toc_entries(getattr(renderer, 'toc_tokens', []))

            html = self._process_code_blocks(html, languages)

            complete_html = '''<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <style>
        body {
            font-family: "Microsoft YaHei", "PingFang SC", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            margin: 0 auto;
            padding: 24px 40px;
            max-width: 900px;
            line-height: 1.8;
            color: #37352f;
            font-size: 15px;
        }
        h1, h2, h3, h4, h5, h6 {
            color: #37352f;
            font-weight: 700;
            margin-top: 1.8em;
            margin-bottom: 0.5em;
            line-height: 1.4;
        }
        h1 { font-size: 2em; margin-top: 0; }
        h2 { font-size: 1.5em; border-bottom: 1px solid #e8e5e0; padding-bottom: 0.3em; }
        h3 { font-size: 1.25em; }
        p { margin-bottom: 0.8em; line-height: 1.8; }
        ul, ol { margin-bottom: 0.8em; padding-left: 1.8em; }
        li { margin-bottom: 0.4em; line-height: 1.8; }
        code {
            background: #f7f6f3;
            padding: 2px 6px;
            border-radius: 4px;
            font-family: 'Cascadia Code', Consolas, 'Liberation Mono', Menlo, monospace;
            font-size: 0.88em;
            color: #eb5757;
        }
        pre {
            background: #f9f8f6;
            padding: 10px 14px;
            border-radius: 0;
            margin: 0;
            border: none;
        }
        pre code { background: none; padding: 0; color: inherit; font-size: 13px; line-height: 1.6; }
        a { color: #2eaadc; text-decoration: none; }
        a:hover { text-decoration: underline; }
        blockquote {
            border-left: 3px solid #37352f;
            padding: 4px 16px; margin: 1em 0;
            color: #6b6b6b; background: #f7f6f3;
        }
        table { border-collapse: collapse; width: 100%; margin: 1em 0; }
        th, td { padding: 10px 14px; text-align: left; border: 1px solid #e8e5e0; line-height: 1.7; }
        th { background-color: #f7f6f3; font-weight: 600; color: #37352f; }
        img { max-width: 100%; height: auto; margin: 1em 0; }
        hr { border: none; border-top: 1px solid #e8e5e0; margin: 2em 0; }
        ''' + self.markdown_css + '''
    </style>
</head>
<body>
    ''' + html + '''
</body>
</html>'''

            self.render_cache[text] = {
                'html': complete_html,
                'toc_entries': self.toc_entries.copy(),
            }

            return complete_html
        except Exception as e:
            return f'<html><body><p>Error rendering Markdown: {str(e)}</p></body></html>'

    def get_toc_entries(self):
        return self.toc_entries
