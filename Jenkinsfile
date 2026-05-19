
@Library('my-shared-library') _


script {
    if (env.BRANCH_NAME == 'dev') {
        devPipeline()
    } else if (env.BRANCH_NAME == 'main') {
        preProdPipeline()
    } else {
        echo "Other branch or tag detected: ${env.BRANCH_NAME}"
    }

