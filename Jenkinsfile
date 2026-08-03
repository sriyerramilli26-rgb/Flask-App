pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git 'https://github.com/sriyerramilli26-rgb/Flask-App.git'
            }
        }
        stage ('build'){
            steps {
                 sh 'docker build -t employee.directory:${BUILD_NUMBER} .'
            }
        }
        
        stage('Validation'){
            steps {
                sh 'docker images'
                sh 'docker ps'
            }
        }
    }
}