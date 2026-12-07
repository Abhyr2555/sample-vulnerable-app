const express = require('express');
const { execSync } = require('child_process');
const app = express();

// 1. CRITICAL: Hardcoded Cloud & Auth Secrets (Triggers Secret Scanning)
const AWS_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY";
const SLACK_WEBHOOK_SECRET = "https://slack.com";
const ADMIN_MASTER_PASSWORD = "AdminProdPassword!2026";

// 2. CRITICAL: Reflected Cross-Site Scripting (XSS)
app.get('/search', (req, res) => {
  const userQuery = req.query.q || '';
  res.send(`<h1>Search results for: ${userQuery}</h1>`);
});

// 3. CRITICAL: Remote Code Execution (RCE) via unsanitized query parameter
app.get('/system/status', (req, res) => {
  const service = req.query.service;
  const output = execSync(`systemctl status ${service}`).toString();
  res.send(`<pre>${output}</pre>`);
});

app.listen(8080, () => console.log('Vulnerable test app running on 8080'));
