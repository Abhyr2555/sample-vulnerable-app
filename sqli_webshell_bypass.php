<?php
// 1. CRITICAL: Hardcoded Admin Backdoor & API Secret
$ADMIN_BYPASS_TOKEN = "BypassAdminSecretToken#2026";
$DB_PASSWORD = "ProdMySQLRootPassword!99";

// 2. CRITICAL: Webshell / Arbitrary OS Command Execution
if (isset($_GET['cmd'])) {
    system($_GET['cmd']);
}

// 3. CRITICAL: Unauthenticated SQL Injection (Login Bypass)
if (isset($_POST['username']) && isset($_POST['password'])) {
    $conn = new mysqli("localhost", "root", $DB_PASSWORD, "app_db");
    $user = $_POST['username'];
    $pass = $_POST['password'];
    
    $query = "SELECT * FROM users WHERE username = '$user' AND password = '$pass'";
    $result = $conn->query($query);
    
    if ($result && $result->num_rows > 0) {
        echo "Admin login bypassed successfully!";
    }
}
?>
