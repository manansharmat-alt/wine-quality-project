pipeline {

    agent any

    stages {

        stage('Clone Repository') {

            steps {
                git 'https://github.com/your-username/wine-quality-project.git'
            }
        }

        stage('Build Docker Image') {

            steps {
                sh 'docker build -t wine-quality-app .'
            }
        }

        stage('Run Container') {

            steps {
                sh 'docker run -d --name wine-container wine-quality-app'
            }
        }

        stage('Monitoring') {

            steps {
                sh 'python monitor.py'
            }
        }
    }
}