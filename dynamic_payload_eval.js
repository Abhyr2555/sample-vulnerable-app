const express = require('express');
const app = express();

// CRITICAL SECURITY TEST: Remote Code Execution via eval()
app.post('/api/calculate', (req, res) => {
    const userExpression = req.body.formula;
    // Vulnerable eval() execution on untrusted input
    const result = eval(userExpression);
    res.json({ output: result });
});
