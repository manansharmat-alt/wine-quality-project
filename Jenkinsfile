pipeline {

    agent any

    stages {

        stage('Clone Repository') {

            steps {
               git branch: 'main',url: 'https://github.com/manansharmat-alt/wine-quality-project.git'
            }
        }

        stage('Build Docker Image') {

            steps {
                sh 'docker build -t wine-quality-app .'
            }
        }

        stage('Run Container') {

            steps {
                sh '''
                docker stop wine-container || true
                docker rm wine-container || true

                docker run -d --name wine-container wine-quality-app
                '''
            }
        }

        stage('Monitoring') {

            steps {
                sh 'python3 monitor.py'
            }
        }
    }
}
