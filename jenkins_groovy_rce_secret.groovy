pipeline {
    agent any

    environment {
        // 1. CRITICAL: Hardcoded Jenkins, AWS & SonarQube Secrets (Triggers Secret Scanning)
        AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
        AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
        JENKINS_ADMIN_TOKEN = "11a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6"
        PROD_DB_PASSWORD = "ProdJenkinsDbPassword@2026!"
    }

    stages {
        stage('Dynamic Build Hook') {
            steps {
                script {
                    // 2. CRITICAL: Remote Code Execution (RCE) via GroovyShell.evaluate()
                    def userHook = params.CUSTOM_GROOVY_SCRIPT ?: "println 'running'"
                    new GroovyShell().evaluate(userHook)

                    // 3. CRITICAL: OS Command Injection via unescaped parameter interpolation
                    sh "curl -X POST https://deploy.internal -d 'branch=${params.TARGET_BRANCH}&pass=${PROD_DB_PASSWORD}'"
                }
            }
        }
    }
}
