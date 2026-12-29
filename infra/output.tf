# 출력
output "ecs_cluster_name"{
    value=aws_cluster.generator.name
}

output "ecr_repo_url"{
    value = aws_ecr_repository.generator.repository_url
}
output "ecr_repo_url"{
    value = aws_ecr_repository.generator.repository_url
}
output "cloudwatch_log_group"{
    value = aws_cloudwatch_log_group.generator.name
}

output "ecs_task_definition_arn"{
    value = aws_cloudwatch_log_group.generator.name
}