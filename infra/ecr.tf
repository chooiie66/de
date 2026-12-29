# 저장소 구성
resource "aws_ecr_repository" "web" {
  # 저장소의 이름
  name = "${local.repository_name}/web"
  image_tag_mutability = "MUTABLE"  # 같은 태그로 이미지 갱신 허용
  force_delete = true               # 저장소 삭제 시 이미지 같이 삭제 여부
  image_scanning_configuration {    # 이미지 푸시 시 자동검사
    scan_on_push = true
  }
  tags = {
    Name = "${local.cluster_name}-ecr-loggen-repo"
  }
}