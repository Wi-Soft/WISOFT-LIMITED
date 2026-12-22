class NavigationLoaderMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        if (
            request.path.startswith('/loader/')
            or not hasattr(response, 'content')
            or 'text/html' not in response.get('Content-Type', '')
        ):
            return response

        script = """
<script>
(function () {
    function showLoader() {
        if (document.getElementById('navigation-loader-overlay')) return;
        var overlay = document.createElement('div');
        overlay.id = 'navigation-loader-overlay';
        overlay.style.cssText = 'position:fixed;inset:0;z-index:99999;background:#151515;color:white;display:flex;align-items:center;justify-content:center;font-family:Arial,sans-serif';
        overlay.innerHTML = '<div style="text-align:center"><h1>TILES<span style="color:#d6a85f">.</span></h1><p>Preparing your experience...</p></div>';
        document.body.appendChild(overlay);
    }

    document.addEventListener('click', function (event) {
        var link = event.target.closest('a[href]');
        if (!link || event.defaultPrevented || event.button !== 0 ||
            event.metaKey || event.ctrlKey || event.shiftKey || event.altKey ||
            link.target || link.hasAttribute('download') || link.hasAttribute('data-no-loader')) return;

        var url = new URL(link.href, window.location.href);
        if (url.origin !== window.location.origin || url.pathname === '/loader/') return;
        if (url.hash && url.pathname === window.location.pathname && url.search === window.location.search) return;

        event.preventDefault();
        window.location.href = '/loader/?next=' + encodeURIComponent(url.pathname + url.search + url.hash);
    });

    document.addEventListener('submit', function () {
        showLoader();
    });
})();
</script>
"""
        content = response.content.decode(response.charset)
        if '</body>' in content:
            content = content.replace('</body>', script + '</body>', 1)
        else:
            content += script
        response.content = content
        response['Content-Length'] = str(len(response.content))
        return response
