# 목표 시스템
```
# →  ← ↓ ↑
# 로그 발생기 ( fargate, ECS )
    ↓
    kinesis
    ↓
    firehose  → s3 (bronze) (raw data) : 원본 데이터 보관 (기간 설정 -> 정책)
    ↓
    kinesis
    ↓
    flink → 비정상 데이터 Kinesis → firehose → s3 rejected
    ( 검증/정제/변환 등 전처리 수행, 실시간 스트리밍에서 데이터 전처리 수행 서비스) 
    ↓
    정상 데이터 Kinesis
    ↓
    firehose
    ↓
    s3 silver (transform data) : 전처리된 데이터 보관 -> 골드로 진행 단계

```

# flink
- 대상 : 실시간 스트리밍 데이터
- 목표 : 실행 가능한 분석 정보를 확보하기 위해 전처리/정제 등 작업 수행
- 특징 : 
        - 거의 지연 없음. 실시간 처리
- 실시간성: 
        - 실시간 처리 : flink(고비용), lambda(서버리스, 저비용)
            - 코드를 외부에서 작성(라이브러리(패키지) 추가) => 업로드
            - 언어 : 자바, 파이썬, node 등... 
        - 실시간 처리 필요없다면 -> airflow를 사용해 pandas/polars/spark로 처리
