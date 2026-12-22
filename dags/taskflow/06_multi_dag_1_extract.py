# 1. 모듈
from datetime import timedelta
import pendulum
from airflow.sdk import dag,task, get_current_context
# 다른 dag 구동을 위한 오퍼레이터 가져오기
from airflow.providers.standard.operators.trigger_dagrun import TriggerDagRunOperator0
from common.sensor import extract_rows, save_json

# 2.전역변수 (옵션)
KST = pendulum.timezone("Asia/Seoul") # 한국 표준 시


# 3. DAG 정의
@dag(
     dag_id         = "06_multi_dag_1_extract", # 수정
     description    = "멀티 dag 1 extract",  # 수정
     default_args   = {
        "owner"             : "ai-cp2-07",
        "depends_on_past"   : False,  
        "retries"           : 1,          
        "retry_delay"       : timedelta(minutes=1),
     },
     schedule       = "@once",
     start_date     = pendulum.datetime(2026, 12, 20, tz=KST),
     catchup        = False,
     tags           = ["multi-dag","etl"] # 수정
)

def multi_dag_1_extract():
    # 3-1. extract 후 csv 저장 후 경로 xcom 등록
    @task(task_id="extract")
    def extract():
        c = get_current_context()
        # extract 처리
        rows = extract_rows(c)
        # json 저장
        path = save_json(rows,c)
        # 저장 경로 xcom 등록
        return path
    pass

# 4. DAG생성
multi_dag_1_extract()