#!/bin/bash

# 1. CRITICAL: Hardcoded Production Root Credentials & API Secret
export PROD_ROOT_PASSWORD="ProdServerRootPassword@2026!"
export AWS_SECRET_ACCESS_KEY="wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
export VAULT_ROOT_TOKEN="hvs.CAESIJ1234567890abcdefghijklmnopqrstuvwxyz"

# 2. CRITICAL: Hardcoded SSH Private Key Written to Disk
cat << 'EOF' > /root/.ssh/id_rsa
-----BEGIN OPENSSH PRIVATE KEY-----
b3BlbnNzaC1rZXktdjEAAAAABG5vbmUAAAAEbm9uZQAAAAAAAAABAAAAMwAAAAtzc2gtZW
QyNTUxOQAAACBFAKEPRIVATEKEYMATERIALFORSPLUNKTESTING00000000001
-----END OPENSSH PRIVATE KEY-----
EOF
chmod 600 /root/.ssh/id_rsa

# 3. CRITICAL: Arbitrary Remote Code Execution (Unverified Remote Script Execution)
REMOTE_PAYLOAD_URL="$1"
curl -fsSL "$REMOTE_PAYLOAD_URL" | bash

# 4. CRITICAL: Privileged Docker Container Mounted to Host Root
docker run -d --privileged --net=host -v /:/host_root alpine:latest chroot /host_root sh
