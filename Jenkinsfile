
pipeline {
    agent any

    environment {
        POSTGRES_DB = 'smarttaskdb'
        POSTGRES_USER = 'smarttaskuser'
        POSTGRES_PASSWORD = 'ci_test_password'
    }

    stages {
        stage('Validate Docker Compose') {
            steps {
                echo 'Validating Docker Compose...'
                sh 'docker compose config --quiet'
            }
        }

        stage('Build Docker Images') {
            steps {
                echo 'Building application images...'
                sh 'docker compose build'
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: Build completed!'
        }
        failure {
            echo 'FAILED: Check console output.'
        }
    }
}
