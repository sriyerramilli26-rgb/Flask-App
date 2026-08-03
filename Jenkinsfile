pipeline {
    agent any

    stages {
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