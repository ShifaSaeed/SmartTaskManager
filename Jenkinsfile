
pipeline {
    agent any

    stages {
        stage('Validate Docker Compose') {
            steps {
                echo 'Checking Docker Compose configuration...'
                sh 'docker compose -f docker-compose.yml config --quiet'
            }
        }

        stage('Build Docker Images') {
            steps {
                echo 'Building all application images...'
                sh 'docker compose -f docker-compose.yml build'
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: All Docker images built successfully!'
        }

        failure {
            echo 'FAILED: Please check the pipeline logs.'
        }
    }
}
