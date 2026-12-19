pipeline {
    agent any

    environment {
        IMAGE_NAME = 'dockerized-web-app'
        IMAGE_TAG = "jenkins-${BUILD_NUMBER}"
        CONTAINER_NAME = 'jenkins-cicd-test'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t ${IMAGE_NAME}:${IMAGE_TAG} .'
            }
        }

        stage('Run Container') {
            steps {
                sh '''
                    docker rm -f ${CONTAINER_NAME} || true
                    docker run -d --name ${CONTAINER_NAME} ${IMAGE_NAME}:${IMAGE_TAG}
                '''
            }
        }

        stage('Test Application') {
            steps {
                sh '''
                    for i in $(seq 1 15); do
                        if docker exec ${CONTAINER_NAME} python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/')" ; then
                            echo "Application test passed!"
                            exit 0
                        fi
                        sleep 2
                    done

                    echo "Application test failed!"
                    docker logs ${CONTAINER_NAME} || true
                    exit 1
                '''
            }
        }
    }

    post {
        always {
            sh 'docker rm -f jenkins-cicd-test || true'
        }
        success {
            echo 'CI/CD pipeline completed successfully!'
        }
        failure {
            echo 'CI/CD pipeline failed. Check the console output.'
        }
    }
}
