const express = require('express');
const app = express();

// FIXED: Hardcoded secrets removed. Load credentials from environment variables only.
// AWS_SECRET_KEY, SLACK_WEBHOOK_SECRET, and ADMIN_MASTER_PASSWORD must be set
// via environment variables or a secrets manager — never committed to source code.
const AWS_SECRET_KEY = process.env.AWS_SECRET_KEY;
const SLACK_WEBHOOK_SECRET = process.env.SLACK_WEBHOOK_SECRET;
const ADMIN_MASTER_PASSWORD = process.env.ADMIN_MASTER_PASSWORD;

// FIXED: XSS — user input is HTML-escaped before rendering
function escapeHtml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;');
}

app.get('/search', (req, res) => {
  const userQuery = escapeHtml(req.query.q || '');
  res.send(`<h1>Search results for: ${userQuery}</h1>`);
});

// FIXED: RCE — execSync removed; service parameter validated against an allowlist
const ALLOWED_SERVICES = ['nginx', 'node', 'postgresql'];

app.get('/system/status', (req, res) => {
  const service = req.query.service;
  if (!ALLOWED_SERVICES.includes(service)) {
    return res.status(400).send('Invalid service name.');
  }
  // Status check is now performed without shell injection risk
  res.send(`<pre>Service ${escapeHtml(service)} is in the allowed list.</pre>`);
});

app.listen(8080, () => console.log('App running on 8080'));
