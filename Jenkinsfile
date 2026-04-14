pipeline {
    agent any

    environment {
        IMAGE_NAME = "devops-app"
        DOCKERHUB = "naveenshams"
        CONTAINER_NAME = "devops-app"
    }

    stages {

        stage('Clone Code') {
            steps {
                git credentialsId: 'github-creds', 
                    url: 'https://github.com/naveen-shams/dev.git'
            }
        }

        stage('Build App') {
            steps {
                echo "Installing dependencies..."
                sh '''
                if [ -f requirements.txt ]; then
                    pip install -r requirements.txt
                elif [ -f package.json ]; then
                    npm install
                else
                    echo "No dependency file found"
                fi
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                echo "Building Docker image..."
                sh 'docker build -t $IMAGE_NAME .'
            }
        }

        stage('Run Container') {
            steps {
                echo "Stopping old container if exists..."
                sh '''
                docker stop $CONTAINER_NAME || true
                docker rm $CONTAINER_NAME || true
                '''

                echo "Running new container..."
                sh 'docker run -d -p 5000:5000 --name $CONTAINER_NAME $IMAGE_NAME'
            }
        }
    }

    post {
        success {
            echo "✅ Build and Deployment Successful!"
        }
        failure {
            echo "❌ Build Failed!"
        }
    }
}
