pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    stages {
        // stage('Run tests') {
        //     agent {
        //         docker {
        //             image 'python:3.12-slim'
        //             reuseNode true
        //         }
        //     }
        //     steps {
        //         sh '''
        //             python -m venv .venv
        //             . .venv/bin/activate
        //             python -m pip install -r requirements-dev.txt
        //             python -m pytest --junitxml=test-results.xml
        //         '''
        //     }
        //     post {
        //         always {
        //             junit allowEmptyResults: true, testResults: 'test-results.xml'
        //         }
        //     }
        // }

        stage('Build and push Docker image') {
            steps {
                script {
                    def imageTag = env.BRANCH_NAME.replaceAll(/[^A-Za-z0-9_.-]/, '-')
                    def image = docker.build("fmunirdev/it-training:${imageTag}")

                    docker.withRegistry('https://index.docker.io/v1/', 'it-training-dh-id') {
                        image.push()
                        image.push('latest')
                    }
                }
            }
        }
    }

    post {
        cleanup {
            sh 'rm -rf .venv test-results.xml'
        }
    }
}

