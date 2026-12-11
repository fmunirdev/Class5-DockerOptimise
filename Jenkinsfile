pipeline {
    agent {
        docker {
            image 'python:3.12-slim'
        }
    }

    stages {
        stage('Test') {
            steps {
                sh '''
                    python -m venv .venv
                    .venv/bin/python -m pip install --upgrade pip
                    .venv/bin/python -m pip install -r requirements.dev.txt
                    .venv/bin/python -m pytest tests
                '''
            }
        }
    }
}
