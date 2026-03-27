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
        self.code_blocks = {}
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

    def _process_code_blocks(self, html_content):
        """Add line numbers, language label, and copy button to code blocks."""
        self.code_blocks = {}
        block_counter = [0]

        def replace_pre_block(match):
            full_match = match.group(0)
            block_counter[0] += 1
            block_id = f'codeblock_{block_counter[0]}'

            # Detect language from codehilite class
            lang = ''
            class_match = re.search(r'class="codehilite\s*(\w*)"', full_match)
            if class_match and class_match.group(1):
                lang = class_match.group(1)

            # If no codehilite class, try to detect from <code class="language-xxx">
            if not lang:
                lang_match = re.search(r'<code[^>]*class="[^"]*language-(\w+)', full_match)
                if lang_match:
                    lang = lang_match.group(1)

            # Extract raw code text for clipboard
            code_match = re.search(r'<code[^>]*>(.*?)</code>', full_match, re.DOTALL)
            if code_match:
                raw_code = code_match.group(1)
                # Strip HTML tags to get plain text
                raw_code = re.sub(r'<[^>]+>', '', raw_code)
                raw_code = html_module.unescape(raw_code).strip()
            else:
                raw_code = re.sub(r'<[^>]+>', '', full_match)
                raw_code = html_module.unescape(raw_code).strip()

            self.code_blocks[block_id] = raw_code

            # Build line numbers
            lines = raw_code.split('\n')
            line_count = len(lines)
            line_nums_html = ''.join(
                f'<span class="line-num">{i}</span>' for i in range(1, line_count + 1)
            )

            lang_display = lang.upper() if lang else 'CODE'

            # Build the enhanced code block
            header = f'''<div class="code-header">
                <span class="code-lang">{lang_display}</span>
                <a href="copy://{block_id}" class="code-copy-btn">复制</a>
            </div>'''

            # Wrap original pre/code in a container with line numbers
            code_body = f'''<div class="code-body">
                <div class="line-numbers">{line_nums_html}</div>
                <div class="code-content">{full_match}</div>
            </div>'''

            return f'<div class="code-block-wrapper">{header}{code_body}</div>'

        # Match <pre> blocks (including codehilite divs wrapping pre)
        # First try codehilite div wrapper
        result = re.sub(
            r'<div class="codehilite[^"]*">(\s*<pre>.*?</pre>\s*)</div>',
            lambda m: replace_pre_block(m),
            html_content,
            flags=re.DOTALL
        )
        # Then standalone <pre> blocks not already wrapped
        result = re.sub(
            r'(?<!<div class="code-content">)<pre>.*?</pre>',
            lambda m: replace_pre_block(m),
            result,
            flags=re.DOTALL
        )

        return result

    def get_code_block(self, block_id):
        """Get code text by block ID for clipboard copy."""
        return self.code_blocks.get(block_id, '')

    def render_markdown(self, text):
        if text in self.render_cache:
            cached = self.render_cache[text]
            self.toc_entries = cached['toc_entries']
            self.code_blocks = cached['code_blocks']
            return cached['html']

        try:
            self.ensure_markdown_engine()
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

            # Process code blocks to add line numbers, lang label, copy button
            html = self._process_code_blocks(html)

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
            -webkit-font-smoothing: antialiased;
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

        /* Code block wrapper */
        .code-block-wrapper {
            border: 1px solid #e8e5e0;
            border-radius: 8px;
            margin: 1.2em 0;
            overflow: hidden;
            background: #f9f8f6;
        }
        .code-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 6px 14px;
            background: #f0efec;
            border-bottom: 1px solid #e8e5e0;
            font-size: 12px;
        }
        .code-lang {
            color: #9b9a97;
            font-weight: 600;
            font-family: "Microsoft YaHei", sans-serif;
            letter-spacing: 0.5px;
        }
        .code-copy-btn {
            color: #2eaadc;
            text-decoration: none;
            font-size: 12px;
            padding: 2px 10px;
            border-radius: 4px;
            border: 1px solid #2eaadc60;
            font-family: "Microsoft YaHei", sans-serif;
        }
        .code-body {
            display: flex;
            overflow-x: auto;
        }
        .line-numbers {
            padding: 12px 0;
            text-align: right;
            user-select: none;
            border-right: 1px solid #e8e5e0;
            background: #f0efec;
            min-width: 40px;
            flex-shrink: 0;
        }
        .line-num {
            display: block;
            padding: 0 10px;
            font-family: 'Cascadia Code', 'SFMono-Regular', Consolas, monospace;
            font-size: 13px;
            line-height: 1.6;
            color: #b4b2ad;
        }
        .code-content {
            flex: 1;
            overflow-x: auto;
            min-width: 0;
        }
        .code-content pre {
            margin: 0;
            padding: 12px 16px;
            background: transparent;
            border: none;
            border-radius: 0;
        }
        .code-content code {
            font-family: 'Cascadia Code', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace;
            font-size: 13px;
            line-height: 1.6;
            background: none;
            padding: 0;
            color: inherit;
        }

        /* Inline code */
        code {
            background: #f7f6f3;
            padding: 2px 6px;
            border-radius: 4px;
            font-family: 'Cascadia Code', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace;
            font-size: 0.88em;
            color: #eb5757;
        }
        pre { background: #f9f8f6; padding: 14px 16px; border-radius: 8px; overflow-x: auto; margin: 1em 0; border: 1px solid #e8e5e0; }
        pre code { background: none; padding: 0; color: inherit; font-size: 13px; line-height: 1.6; }

        a { color: #2eaadc; text-decoration: none; border-bottom: 1px solid #2eaadc40; }
        a:hover { border-bottom-color: #2eaadc; }
        blockquote {
            border-left: 3px solid #37352f;
            padding: 4px 16px; margin: 1em 0;
            color: #6b6b6b; background: #f7f6f3;
            border-radius: 0 8px 8px 0;
        }
        table { border-collapse: collapse; width: 100%; margin: 1em 0; }
        th, td { padding: 10px 14px; text-align: left; border: 1px solid #e8e5e0; line-height: 1.7; }
        th { background-color: #f7f6f3; font-weight: 600; color: #37352f; }
        tr:hover td { background-color: #fafaf8; }
        img { max-width: 100%; height: auto; margin: 1em 0; border-radius: 8px; }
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
                'code_blocks': self.code_blocks.copy(),
            }

            return complete_html
        except Exception as e:
            return f'<html><body><p>Error rendering Markdown: {str(e)}</p></body></html>'

    def get_toc_entries(self):
        return self.toc_entries
