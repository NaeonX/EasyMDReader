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
            import markdown as markdown_module
            from pygments.formatters import HtmlFormatter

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
        body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; margin: 20px; line-height: 1.6; color: #333; }
        h1, h2, h3, h4, h5, h6 { color: #111; margin-top: 1.5em; margin-bottom: 0.75em; font-weight: 600; }
        h1 { font-size: 2em; }
        h2 { font-size: 1.5em; }
        h3 { font-size: 1.25em; }
        p { margin-bottom: 1em; }
        ul, ol { margin-bottom: 1em; padding-left: 2em; }
        li { margin-bottom: 0.5em; }
        pre { background: #f6f8fa; padding: 16px; border-radius: 6px; overflow-x: auto; margin-bottom: 1em; }
        code { background: #f6f8fa; padding: 2px 4px; border-radius: 3px; font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; font-size: 0.9em; }
        pre code { background: none; padding: 0; }
        a { color: #0366d6; text-decoration: none; }
        a:hover { text-decoration: underline; }
        blockquote { border-left: 4px solid #eaecef; padding-left: 16px; margin: 1em 0; color: #6a737d; }
        table { border-collapse: collapse; width: 100%; margin-bottom: 1em; }
        th, td { padding: 8px; text-align: left; border-bottom: 1px solid #eaecef; }
        th { background-color: #f6f8fa; font-weight: 600; }
        img { max-width: 100%; height: auto; margin: 1em 0; }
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