@Library('my-shared-library') _

pipeline {
    agent any
    stages {
        stage('Trigger Branch Pipeline') {
            steps {
                script {
                    if (env.BRANCH_NAME == 'dev') {
                        echo 'Branch dev detected! Launching Dev Pipeline...'
                        devPipeline()
                    } else if (env.BRANCH_NAME == 'main') {
                        echo 'Branch main detected! Launching Pre-Prod Pipeline...'
                        preProdPipeline()
                    } else if (env.BRANCH_NAME =~ /^v\d+\.\d+\.\d+$/) {
                        echo "Release tag detected: ${env.BRANCH_NAME}! Launching Prod Pipeline..."
                        prodPipeline()
                    } else {
                        echo "Other branch detected: ${env.BRANCH_NAME}"
                    }
                }
            }
        }
    }
}
