pipeline {
    agent {
        docker {
            image 'python:3.12-slim'
            reuseNode true
        }
    }

    stages {
        stage('Test') {
            steps {
                sh '''
                    python -m venv --copies .venv
                    . .venv/bin/activate
                    python -m pip install -r requirements.dev.txt
                    python -m pytest --junitxml=test-results.xml
                '''
            }
        }
    }
}
