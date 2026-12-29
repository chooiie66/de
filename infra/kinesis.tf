# [브론즈 추가] 로그 데이터를 직접 받아서 스트리밍 처리(샤드(전용회선)설정) 하여 firehose로 전달
# Kinesis Data Stream : KDS
# 온디맨드 : 데이터 트래픽 양을 예측 하지 못함. 자동으로 샤드 수를 조정
# [v]프로비저닝 : 데이터 트래픽을 예측하여서 샤드 수 고정
resource "aws_kinesis_stream" "logs"{
    name = local.Kinesis_stream_name
}