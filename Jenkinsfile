pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps {
                git url: 'https://github.com/Infrathrone-Devops-Park/python-demo.git', branch: 'main'
            }
        }
        stage('SonarQube analysis') {
            steps {
                script {
                    def scannerHome = tool 'sonar-scanner'   // the tool configured in Jenkins
                    withSonarQubeEnv('sonar') {               // injects server URL + token
                        sh "${scannerHome}/bin/sonar-scanner"
                    }
                }
            }
        }
        stage('Quality Gate') {
            steps {
                timeout(time: 2, unit: 'MINUTES') {
                    waitForQualityGate abortPipeline: true     // fail build if gate fails
                }
            }
        }
    }
}
