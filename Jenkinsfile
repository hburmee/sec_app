pipeline {
    agent any
    environment {
        IMAGE = "secure-app:${BUILD_NUMBER}"
        REPORT_JSON = "trivy-report.json"
    }
    stages {
        stage('Checkout'){ steps{ checkout scm } }
        stage('Build & Unit Test'){
            steps{
                sh 'python3 -m pip install -r requirements.active || true'
                sh 'python3 -m unittest discover -v'
            }
        }
        stage('Build Docker Image'){
            steps{ sh 'docker build -t ${IMAGE} -f Dockerfile.active .' }
        }
        stage('Security Scan'){
            steps{
                sh """docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy:latest image --format json --output ${REPORT_JSON} ${IMAGE} || true"""
            }
            post{ always{ archiveArtifacts artifacts: "${REPORT_JSON}" } }
        }
        stage('Evaluate Security'){
            steps{ sh 'python3 scripts/evaluate_trivy.py ${REPORT_JSON}' }
        }
        stage('Deploy (Mock)'){
            when{ expression{ currentBuild.result==null || currentBuild.result=="SUCCESS" } }
            steps{ sh 'echo Mock Deploy: ${IMAGE}' }
        }
    }
    post{
        always{ sh 'python3 scripts/send_webex_notification.py ${REPORT_JSON}' }
    }
}
