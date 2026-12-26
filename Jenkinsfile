pipeline {
    agent any

    environment {
        IMAGE = "devops-app:${env.BUILD_NUMBER}"
        CONTAINER = 'devops-app'
    }

    options {
        timeout(time: 15, unit: 'MINUTES')
        disableConcurrentBuilds()
    }

    stages {
        stage('Build image') {
            steps {
                sh 'docker build -t "$IMAGE" .'
            }
        }

        stage('Test') {
            steps {
                sh 'docker run --rm "$IMAGE" python -m unittest -v'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f "$CONTAINER" || true
                    docker run -d -p 5000:5000 --restart unless-stopped --name "$CONTAINER" "$IMAGE"
                '''
            }
        }
    }

    post {
        success {
            echo 'Build, test and deploy finished.'
        }
        failure {
            echo 'Something failed. See the log above.'
        }
    }
}
