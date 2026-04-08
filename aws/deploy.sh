#!/bin/bash
# ============================================================
# AWS Deployment Script — Enterprise LLM Platform
# Pushes Docker image to ECR and deploys to ECS Fargate
# ============================================================
# Prerequisites:
#   - AWS CLI configured (aws configure)
#   - Docker installed and running
#   - Existing ECS cluster named: enterprise-llm-cluster
#
# Usage:
#   chmod +x aws/deploy.sh
#   ./aws/deploy.sh
# ============================================================

set -e

AWS_REGION="us-east-1"
AWS_ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
ECR_REPO="enterprise-llm"
IMAGE_TAG="latest"
ECR_URI="${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com/${ECR_REPO}:${IMAGE_TAG}"
ECS_CLUSTER="enterprise-llm-cluster"
ECS_SERVICE="enterprise-llm-service"
TASK_FAMILY="enterprise-llm-task"

echo "==> AWS Account : $AWS_ACCOUNT_ID"
echo "==> Region      : $AWS_REGION"
echo "==> ECR URI     : $ECR_URI"

# 1. Create ECR repo if it doesn't exist
echo ""
echo "==> Creating ECR repository (if not exists)..."
aws ecr describe-repositories --repository-names $ECR_REPO --region $AWS_REGION > /dev/null 2>&1 || \
    aws ecr create-repository --repository-name $ECR_REPO --region $AWS_REGION

# 2. Authenticate Docker to ECR
echo ""
echo "==> Logging in to ECR..."
aws ecr get-login-password --region $AWS_REGION | \
    docker login --username AWS --password-stdin "${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com"

# 3. Build and push Docker image
echo ""
echo "==> Building Docker image..."
docker build -t $ECR_REPO .

echo ""
echo "==> Tagging image..."
docker tag "${ECR_REPO}:${IMAGE_TAG}" $ECR_URI

echo ""
echo "==> Pushing image to ECR..."
docker push $ECR_URI

# 4. Register a new ECS task definition
echo ""
echo "==> Registering ECS task definition..."
aws ecs register-task-definition \
    --family $TASK_FAMILY \
    --network-mode awsvpc \
    --requires-compatibilities FARGATE \
    --cpu "1024" \
    --memory "3072" \
    --execution-role-arn "arn:aws:iam::${AWS_ACCOUNT_ID}:role/ecsTaskExecutionRole" \
    --container-definitions "[
        {
            \"name\": \"llm-api\",
            \"image\": \"${ECR_URI}\",
            \"portMappings\": [{\"containerPort\": 8000, \"protocol\": \"tcp\"}],
            \"environment\": [
                {\"name\": \"MODEL_NAME\", \"value\": \"TinyLlama/TinyLlama-1.1B-Chat-v1.0\"}
            ],
            \"logConfiguration\": {
                \"logDriver\": \"awslogs\",
                \"options\": {
                    \"awslogs-group\": \"/ecs/enterprise-llm\",
                    \"awslogs-region\": \"${AWS_REGION}\",
                    \"awslogs-stream-prefix\": \"ecs\"
                }
            }
        }
    ]" \
    --region $AWS_REGION

# 5. Update or create ECS service
echo ""
echo "==> Deploying to ECS..."
SERVICE_EXISTS=$(aws ecs describe-services \
    --cluster $ECS_CLUSTER \
    --services $ECS_SERVICE \
    --region $AWS_REGION \
    --query "services[?status=='ACTIVE'] | length(@)" \
    --output text 2>/dev/null || echo "0")

if [ "$SERVICE_EXISTS" = "1" ]; then
    echo "    Updating existing ECS service..."
    aws ecs update-service \
        --cluster $ECS_CLUSTER \
        --service $ECS_SERVICE \
        --task-definition $TASK_FAMILY \
        --force-new-deployment \
        --region $AWS_REGION
else
    echo "    ECS service not found. Create it manually in the AWS Console or via CloudFormation."
    echo "    Use cluster: $ECS_CLUSTER, task definition: $TASK_FAMILY, port: 8000"
fi

echo ""
echo "Deployment complete!"
echo "Image: $ECR_URI"
