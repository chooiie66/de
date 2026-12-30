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

variable "vpc_cidr" {
  default     = "10.20.0.0/16"
  description = "VPC CIDR, Fargate 전용"
  type        = string
}

variable "public_subnet_cidrs" {
  # 대부분 리전은 AZ가 최소 2개 ~ 4개
  default     = ["10.20.1.0/24", "10.20.2.0/24"]
  description = "AZ 가용영역 2개로 지정"
  type        = list(string)
}

variable "log_retention_days" {
  default     = 7
  type        = number
  description = "로그 저장 기간. 이후 자동 삭제"
}

# fargate 컴퓨팅 옵션
variable "task_cpu" {
  default     = 512
  type        = number
  description = "0.5 vCPU"
}
variable "task_memory" {
  default     = 1024
  type        = number
  description = "Mib"
}

# 이미지의 태그 -> latest
variable "image_tag" {
  default     = "latest"
  type        = string
  description = "task가 정의될 때 참고하는 태그명, 가장 최신을 의미함."
}

# 5. 수정/추가
# [브론즈 추가]
# 샤드 개수
variable "kinesis_shard_count" {
  default     = 1
  type        = number
  description = "KDS"
}
# 몇시간까지 보관할 것인가? 
variable "kinesis_retention_hour" {
  default     = 24
  type        = number
  description = "KDS 미전송 데이터 보관 시간"
}

# 버퍼 용량. (최소 1Mib, 최대 128Mib. 5Mib를 권장.)
# [실버 추가] 공통으로 용량 증설 1 -> 64
variable "firehose_buffer_size" {
  default     = 64
  type        = number
  description = "해당 크기 만큼 데이터가 쌓이면 강제 전송. 실습 상 최소로 정의"
}
variable "firehose_buffer_interval" {
  default     = 60
  type        = number
  description = "해당 시간까지 데이터가 쌓이면 강제 전송. 단 용량이 목표량에 도달하지 않았을 때, 실습 상 나름 최소로 정의"
}

# [실버 추가]
# 실버용/리젝용 kinesis 샤드 수, 데이터 보관시간
# flink 버전, 병렬 처리 수, 용량, 애플리케이션 정보, 옵션 

# 실버용 샤드 개수
variable "silver_kinesis_shard_count" {
  default     = 1
  type        = number
  description = "KDS 샤드 수"
}

# 실버용 몇시까지 보관할 것인가?
variable "silver_kinesis_retention_hour" {
  default     = 24
  type        = number
  description = "KDS 미전송 데이터 보관 시간"

}

# 리젝용 샤드 개수
variable "rejected_kinesis_shard_count" {
  default     = 1
  type        = number
  description = "KDS 샤드 수"
}

# 리젝용 몇시까지 보관할 것인가?
variable "rejected_kinesis_retention_hour" {
  default     = 24
  type        = number
  description = "KDS 미전송 데이터 보관 시간"

}

# flink 관련
variable "flink_runtime_environment" {
  default     = "FLINK-1_20"
  type        = number
  description = "flink의 런타임 환경 버전"
  # 런타임 환경
}
variable "flink_start_application" {
  default     = true
  type        = bool
  description = "실행 옵션. 즉시 실행"
}
# "LATEST" : flink가 가동 후 들어오는 데이터만 처리
# "TRIM_HORIZON" : kinesis에 처리되지 ㅇ낳고 남아있던 과거 데이터도 모두 처리 -> 백필 처리 가능
variable "flink_source_init_position" {
  default     = "LATEST"
  type        = string
  description = "flink가 데이터를 처리할 때 입력원 쪽에서 어디서부터 처리할 것인가?"
}
# flink 어플리케이션 구동 시 병렬 구성에 대한 수치 지정
# kinesis 샤드 1 => flink 병렬 1
variable "flink_parallelism" {
  default     = 1
  type        = number
  description = "병렬 세팅값"
}

# KPU (Kinesis Processing Unit) 하나당 parallel task 수 설정
# KPU 컴퓨팅 과금 단위
# flink_paralleism / flink_parallelism_per_kpu =  필요한 KPU
# Kinesis 샤드 1 => flink 병렬 1, parallelism_per_kpu 1 => 처리되는 KPU는 1
# kinesis 샤드 4 => flink 병렬 4, parallelism_per_kpu 1 => 처리되는 KPU는 4
# kinesis 샤드 4 => flink 병렬 4, parallelism_per_kpu 2 => 처리되는 KPU는 2
# kinesis 샤드 4 => flink 병렬 4, parallelism_per_kpu 4 => 처리되는 kPU는 1

# kinesis 샤드 4 => flink 병렬 2 : flink 1개 task가 샤드 2개(여러개) 담당
# kinesis 샤드 4 => flink 병렬 4 : flink 1개 task가 샤드 1개(여러개) 담당
# kinesis 샤드 4 => flink 병렬 8 : 사용하지 않는 상태 존재함(낭비)
variable "flink_parallelism_per_kpu" {
  default     = "LATEST"
  type        = string
  description = ""
}