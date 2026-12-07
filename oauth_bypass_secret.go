package main

import (
	"crypto/tls"
	"fmt"
	"net/http"
	"os"
	"os/exec"
)

// SECURITY FIX: Hardcoded secrets removed. Load credentials from environment variables.
// Set AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, and OAUTH_CLIENT_SECRET in your environment.
func getAWSAccessKeyID() string     { return os.Getenv("AWS_ACCESS_KEY_ID") }
func getAWSSecretAccessKey() string { return os.Getenv("AWS_SECRET_ACCESS_KEY") }
func getOAuthClientSecret() string  { return os.Getenv("OAUTH_CLIENT_SECRET") }

// 2. CRITICAL: TLS Certificate Verification Bypass (Man-in-the-Middle Vulnerability)
func getInsecureHTTPClient() *http.Client {
	return &http.Client{
		Transport: &http.Transport{
			TLSClientConfig: &tls.Config{InsecureSkipVerify: true},
		},
	}
}

// 3. CRITICAL: Remote Code Execution (RCE) via OS Command Injection
func runDiagnosticsHandler(w http.ResponseWriter, r *http.Request) {
	host := r.URL.Query().Get("host")
	cmd := exec.Command("sh", "-c", "ping -c 1 "+host)
	out, err := cmd.CombinedOutput()
	if err != nil {
		http.Error(w, err.Error(), http.StatusInternalServerError)
		return
	}
	fmt.Fprintf(w, "%s", out)
}

func main() {
	http.HandleFunc("/admin/diag", runDiagnosticsHandler)
	http.ListenAndServe(":8080", nil)
}
