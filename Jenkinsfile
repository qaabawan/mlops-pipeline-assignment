// Humne jo library register ki thi, usko call kar rahe hain
@Library('my-shared-library') _

pipeline {
    agent any

    stages {
        stage('Determine Branch & Trigger Library') {
            steps {
                script {
                    // Check karein ke push kis branch par hua hai
                    if (env.BRANCH_NAME == 'dev') {
                        echo 'Branch dev detected! Triggering Dev Pipeline...'
                        devPipeline() // Library se devPipeline call hoga
                    } 
                    else if (env.BRANCH_NAME == 'main') {
                        echo 'Branch main detected! Triggering Pre-Prod Pipeline...'
                        preProdPipeline() // Library se preProdPipeline call hoga
                    } 
                    else {
                        echo "Other branch or tag detected: ${env.BRANCH_NAME}"
                    }
                }
            }
        }
    }
}
