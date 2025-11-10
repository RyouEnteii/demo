# reporter/html_report.py
import html, json
def severity_class(sev):
    s = (sev or "").lower()
    if s == "high": return "severity-high"
    if s == "medium": return "severity-medium"
    return "severity-low"

def build_html_report(result, title="Static Analysis Report"):
    issues = result.get("issues", [])
    summary = result.get("summary", {})
    parts = []
    parts.append("<!doctype html><html><head><meta charset='utf-8'><title>%s</title>" % html.escape(title))
    parts.append("<meta name='viewport' content='width=device-width, initial-scale=1'>")
    parts.append("<link href='https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/4.6.2/css/bootstrap.min.css' rel='stylesheet'>")
    parts.append("<link href='https://cdn.datatables.net/1.13.6/css/dataTables.bootstrap4.min.css' rel='stylesheet'>")
    parts.append("<style>.severity-high{background:#ffe6e6}.severity-medium{background:#fff7e6}.severity-low{background:#e6fff2}td{vertical-align:middle}</style>")
    parts.append("</head><body><div class='container py-3'>")
    parts.append("<h1 class='mb-3'>%s</h1>" % html.escape(title))
    parts.append("<div class='mb-2'><strong>Total issues:</strong> %d</div>" % len(issues))
    parts.append("<table id='issues' class='table table-sm table-bordered table-hover'><thead class='thead-light'><tr><th>File</th><th>Line</th><th>Type</th><th>Severity</th><th>Message</th></tr></thead><tbody>")
    for it in issues:
        f = html.escape(it.get("file","<unknown>"))
        ln = it.get("lineno",0)
        t = html.escape(it.get("type",""))
        sev = html.escape(it.get("severity",""))
        msg = html.escape(it.get("msg",""))
        cls = severity_class(sev)
        parts.append(f"<tr class='{cls}'><td>{f}</td><td>{ln}</td><td>{t}</td><td>{sev}</td><td>{msg}</td></tr>")
    parts.append("</tbody></table>")
    parts.append("<script src='https://cdnjs.cloudflare.com/ajax/libs/jquery/3.6.4/jquery.min.js'></script>")
    parts.append("<script src='https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/4.6.2/js/bootstrap.bundle.min.js'></script>")
    parts.append("<script src='https://cdn.datatables.net/1.13.6/js/jquery.dataTables.min.js'></script>")
    parts.append("<script src='https://cdn.datatables.net/1.13.6/js/dataTables.bootstrap4.min.js'></script>")
    parts.append("<script>$(document).ready(function(){$('#issues').DataTable({pageLength:25,order:[[1,'asc']]});});</script>")
    parts.append("</div></body></html>")
    return "\n".join(parts)
