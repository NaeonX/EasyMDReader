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
            self.markdown_css = HtmlFormatter().get_style_defs('.codehilite')
            self.renderer_ready = True
        except Exception as e:
            raise Exception(f'Error loading Markdown engine: {str(e)}')
    
    def render_markdown(self, text):
        # Check cache first
        if text in self.render_cache:
            cached_result = self.render_cache[text]
            self.toc_entries = cached_result['toc_entries']
            return cached_result['html']

        try:
            self.ensure_markdown_engine()
            renderer = self.markdown_module.Markdown(
                extensions=['fenced_code', 'codehilite', 'toc']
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

            complete_html = '''<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            margin: 0 auto;
            padding: 24px 40px;
            max-width: 900px;
            line-height: 1.7;
            color: #37352f;
            -webkit-font-smoothing: antialiased;
        }
        h1, h2, h3, h4, h5, h6 {
            color: #37352f;
            font-weight: 700;
            margin-top: 2em;
            margin-bottom: 0.5em;
        }
        h1 { font-size: 2.2em; margin-top: 0; }
        h2 { font-size: 1.6em; border-bottom: 1px solid #e8e5e0; padding-bottom: 0.3em; }
        h3 { font-size: 1.3em; }
        p { margin-bottom: 0.8em; }
        ul, ol { margin-bottom: 0.8em; padding-left: 1.8em; }
        li { margin-bottom: 0.3em; }
        pre {
            background: #f7f6f3;
            padding: 20px;
            border-radius: 8px;
            overflow-x: auto;
            margin: 1em 0;
            border: 1px solid #e8e5e0;
        }
        code {
            background: #f7f6f3;
            padding: 2px 6px;
            border-radius: 4px;
            font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace;
            font-size: 0.88em;
            color: #eb5757;
        }
        pre code { background: none; padding: 0; color: inherit; }
        a { color: #2eaadc; text-decoration: none; border-bottom: 1px solid #2eaadc40; }
        a:hover { border-bottom-color: #2eaadc; }
        blockquote {
            border-left: 3px solid #37352f;
            padding: 4px 16px;
            margin: 1em 0;
            color: #6b6b6b;
            background: #f7f6f3;
            border-radius: 0 8px 8px 0;
        }
        table { border-collapse: collapse; width: 100%; margin: 1em 0; }
        th, td {
            padding: 10px 14px;
            text-align: left;
            border: 1px solid #e8e5e0;
        }
        th {
            background-color: #f7f6f3;
            font-weight: 600;
            color: #37352f;
        }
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
            
            # Store in cache
            self.render_cache[text] = {
                'html': complete_html,
                'toc_entries': self.toc_entries.copy()
            }
            
            return complete_html
        except Exception as e:
            return f'<html><body><p>Error rendering Markdown: {str(e)}</p></body></html>'
    
    def get_toc_entries(self):
        return self.toc_entries