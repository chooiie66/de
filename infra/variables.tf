variable "aws_region" {
  # 서울 리전
  default     = "ap-northeast-2"
  description = "AWS 내 구성된 인프라의 리전 "
  type        = string
}

variable "project_name" {
  default     = "ai-cp2-07-loggen"
  description = "리소스에 적용한 프로젝트 명"
  type        = string
}