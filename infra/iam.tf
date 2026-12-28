# Fargate는 ECR TASK 생성 -> 

# EKS Cluster
# 1. aws_iam_policy_document 정책 조회(data)
data "aws_iam_policy_document" "eks_tasks_assume" {
  statement {
    effect = "Allow" #허가
    actions = ["sts:AssumeRole"]
    # EKS 서비스에서만 해당 역할을 사용하도록 허가.
    principals {
      type        = "Service"
      identifiers = ["ecs-tasks-.amazonaws.com"]
    }
  }
}
# 2. aws_iam_role 역할 생성 (resource)
resource "aws_iam_role" "ecs_cluster" {
  # role 이름(고유)
  name = "${var.project_name}-ecs_role"
  # 조회 후 반영
  assume_role_policy = data.aws_iam_policy_document.ecs_tasks_assume.json
}
# 3. aws_iam_role_policy_attachment 추가정책 role 연결 (resource)
resource "aws_iam_role_policy_attachment" "ecs_attachment" {
    role = aws_iam_role.ecs_role.name
    # aws가 사전에 준비해둔 정책을 연결하여 필요로하는 모든 권한을 획득
    policy_arn = "arn:aws:iam::aws:policy/service_role/AmazonECSTaskExecutionRolePolicy"
}