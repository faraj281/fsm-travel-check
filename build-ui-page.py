"""Generate the two fields of the ServiceNow UI Page from the standalone app."""
import base64
from pathlib import Path

root = Path(__file__).resolve().parent
payload = base64.b64encode((root / "index.html").read_bytes()).decode("ascii")
(root / "servicenow-page.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<j:jelly xmlns:j="jelly:core" trim="false">\n'
    '  <iframe id="fsm_relais_frame" title="Relais — Simulation du déplacement" '
    'style="width:100%;height:72vh;border:0"></iframe>\n</j:jelly>\n',
    encoding="utf-8",
)
client = """(function () {
  var frame = document.getElementById('fsm_relais_frame');
  var modal = GlideModal.get('u_fsm_travel_check');
  var task = (modal && modal.getPreference('fsm_number')) || 'Tâche FSM';
  var label = document.createElement('meta');
  label.name = 'fsm-task';
  label.content = String(task);
  var bytes = Uint8Array.from(atob('PAYLOAD'), function (c) { return c.charCodeAt(0); });
  var page = new TextDecoder().decode(bytes);
  frame.srcdoc = page.replace('<head>', function () { return '<head>' + label.outerHTML; });
})();
"""
(root / "servicenow-client.js").write_text(client.replace("PAYLOAD", payload), encoding="utf-8")
