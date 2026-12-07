package main

import (
	"crypto/tls"
	"fmt"
	"net/http"
	"os/exec"
)

// 1. CRITICAL: Hardcoded Cloud & OAuth Secrets (Triggers Secret Scanning)
const (
	AwsAccessKeyID     = "AKIAIOSFODNN7EXAMPLE"
	AwsSecretAccessKey = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
	OAuthClientSecret  = "ghs_1234567890abcdefghijklmnopqrstuvwxyz"
)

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
