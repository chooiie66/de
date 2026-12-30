# 목표 시스템
- 스마트 팩토리에서 발생되는 데이터를 실시간 처리하여 관제팀 대시보드상에 공급하는 데이터 파이프라인 구성(가정)
```
# → ← ↑ ↓
로그 생성기 (fargate, ECS)
        ↓
    Kinesis → firehose  →  s3 bronze (raw data) : 원본 데이터 보관 (기간 설정->정책). gzip        
        ↓
     flink → 비정상 데이터 Kinesis → firehose → s3 rejected
     (검증/정제/변환등 전처리 수행, 실시간 스트리밍에서 데이터 전처리 수행 서비스)
        ↓
 정상 데이터 Kinesis
        ↓
     firehose (용량, 시간 설정에 따라 지연발생)
        ↓
     s3 silver (transform data) : 전처리된 데이터 보관 -> 골드로 진행 단계, parquet 저장 ← 스키마필요(glue 이용)
```

```
[AWS ECR]
 Docker Image
      │
      ▼
[ECS / Fargate]
 Python 로그 생성기
 정상 데이터 + 오염 데이터 생성
      │
      ▼
[Kinesis Data Streams - Raw]
      │
      ├── [Firehose - Bronze]
      │         │
      │         ▼
      │    [S3 - Bronze]
      │     원본 데이터 / GZIP
      │
      └── [Apache Flink 1.20]
                 │
                 │ 데이터 검증 및 정제
                 │
                 ├── 정상 데이터
                 │       │
                 │       ▼
                 │   [Kinesis - Silver]
                 │       │
                 │       ▼
                 │   [Firehose - Silver] ◀── [Glue Data Catalog]
                 │       │                    스키마 정의
                 │       │ JSON → Parquet
                 │       ▼
                 │   [S3 - Silver]
                 │    정제 데이터 / Parquet(Snappy)
                 │
                 └── 오염 데이터
                         │
                         ▼
                     [Kinesis - Rejected]
                         │
                         ▼
                     [Firehose - Rejected]
                         │
                         ▼
                     [S3 - Rejected]
                      오염 데이터 / GZIP
```

# flink
- 대상 : 실시간/대용량 스트리밍 데이터
- 목표 : 실행 가능한 분석 정보를 확보하기 위해 데이터 전처리/정제등 작업 수행
- 특징 : 
    - 거의 지연 없다, 실시간 처리
    - 실시간 스트림 처리: Kinesis에서 들어오는 데이터를 계속 읽으면서 즉시 처리
    - Stateful Processing: 이전 이벤트 상태를 기억하면서 집계·판단 가능
    - Event Time 지원: 데이터가 실제 발생한 시간을 기준으로 처리 가능
    - Window 처리: 1분, 5분, 1시간 단위 집계 같은 작업에 강함
    - Checkpoint / 장애 복구: 처리 상태를 저장해서 장애 후 이어서 처리 가능
    - Exactly-once 처리 지원: 중복이나 누락을 최소화하는 신뢰성 높은 스트림 처리 가능
    - `대용량 처리에 적합`: 지속적인 고속 이벤트 처리에 Lambda보다 유리
    - 복잡한 처리 가능: 필터링, 변환, 집계, 조인, 이상 탐지 등에 적합
- 실시간성
    - 실시간 처리 : flink(고비용), lambda(서버리스(컴퓨팅 용량 제한존재), 저비용)
        - 코드를 외부에서 작성(라이브러리(패키지) 추가) => 업로드
        - 언어 : 자바, 파이썬, node등... 
    - 실시간 처리 필요 없다면 -> airflow를 사용하여 pandas/polars/spark로 처리 

# 데이터 레이크(저장소 관점)
- 데이터, 소스코드(flink앱, lambda앱, spark 앱, 파이썬 코드)
```
s3 버킷
L bronze/
    L year=.../month=.../day=.../hour=...
L silver/
    L year=.../month=.../day=.../hour=...
L flink/
    L applications/
        L xxxx.zip(*.py, pom.xml, *.jar)
L errors/
    L bronze/
    L silver/

```

# 인프라 구성
```

    - variables.tf              # 1,3,6 수정/추가
    - version.tf
    - provider.tf            
    - [*]locals.tf                 # 2,5 수정/추가
    - vpc.tf
    - sg.tf
    - iam
    - logs.tf
    - ecr.tf                 
    - ecs.tf               
    - [*]output.tf      
    - kinesis.tf           
    - [v]firehose.tf
    - s3.tf
# 신규     
[*]silver.tf           # silver.tf, kinesis, furehose 6
[v]rejected.tf         # silver kinesis, firehose  : 4,7        
[*]glue-silver.tf      # glue 데이터베이스, 테이블, 스키마 구성
flink.tf            # flink 애플리케이션 구성   8
[*]flink-iam.tf        # flink 권한, 역할(= flink,firehose, kinesis) 역할 9. 추가/수정
flink-log.tf        # flink cloudwatch 로그 관리
```
# flink
## 구성
```
flink/
L app
    L main.py           # 엔트리포인트 (실행 메인), 브론즈 레이어 kinesis 읽기
    L transform.py      # 데이터 클리닝, 약간의 전처리, 오류데이터 분류 -> 실버 kinesis/rejected kinesis 전송
                        # 거의 지연 없이 실시간 전처리하여 전송
L target                # 빌드 후(스크립트 제공) 앱을 묶어서 zip으로 생성 => 업로드 됨
    L *.zip             # flink로 업로드 됨
L assembly
    L assembly.xml      # flink 앱(zip) 성분 구성에 대한 정의
L application_properties.json # 로컬 수행 시 input/output kinesis 설정 -> 인프라 구성 후 수정 대기
L pom.xml               # 의존성 파일들을 다운로드가 필요하고 
                        # 이에 대한 명세서 -> 이를 기반으로 다운로드 후 zip 패키징함 
```

## 빌드전 준비
- 1차 빌드 구성, 인프라 구성 후 kinesis arn 변경 후 다시 빌드 수행
- 사전 설치 프로그램 필요
```
# java, maven : java 기반 프로젝트의 라이브러리 의존성 관리, 컴파일, 테스트, 패키징 배포를 자동화하는 빌드 도구.

## 윈도우
winget search Microsoft.OpenJDK
winget install Microsoft.OpenJDK.11

## 윈도우 설정
- JAVA_HOME
- C:\Program Files\Microsoft\

## 맥
brew search microsoft-openjdk
brew install --cask microsoft-openjdk@11
--- 설치후
java -version

# maven
# https://maven.apache.org/download.cgi > apache-maven-3.10.3-bin.zip 다운로드
# 압축 해제
# apache-maven-3.10.3\bin 환경변수 path 추가
```
## 빌드
```
./scripts/build-flink.bat
./scripts/build-flink.sh
---
flink
L target
    L flink-silver.zip
```

# 최종 세팅
```
# 셋업
.\scripts\setup-flink.bat
.\scripts\setup-flink.sh

# flink 상태 체크
# READY -> STARTING -> RUNNING
.\scripts\flink-status.bat
sh ./scripts/flink-status.sh
---
------------------------------------------------------------                                          
|                    DescribeApplication                   |
+--------------------------------+-------------+-----------+
|              Name              |   Runtime   |  Status   |
+--------------------------------+-------------+-----------+
|  ai-cp2-07-loggen-silver-flink |  FLINK-1_20 |  RUNNING  |        <- 확인되면 로그 발생
+--------------------------------+-------------+-----------+
---
# 시작
.\scripts\flink-start.bat
# 중단
.\scripts\flink-stop.bat

# 로그 발생
.\scripts\run-generator.bat smartfactory 300 5 0.01 1 ap-northeast-2 1
```