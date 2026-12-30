# [실버 추가] 리젝 레이어 처리 구성을 위한 kinesis, firehose 통합 구성

resource "aws_kinesis_stream" "rejected" {
  name = local.Kinesis_stream_name
  stream_mode_details {
    stream_mode = "PROVISIONED"
  }
  # 샤드 수 설정
  shard_count = var.kinesis_shard_count
  retention_period = var.kinesis_retention_hour
}