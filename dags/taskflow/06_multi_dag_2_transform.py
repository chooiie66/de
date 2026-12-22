# 1. 모듈
from datetime import timedelta
import pendulum
from airflow.sdk import dag,task, get_current_context

# 2.전역변수 (옵션)
KST = pendulum.timezone("Asia/Seoul") # 한국 표준 시


# 3. DAG 정의
@dag(
     dag_id         = "06_multi_dag_2_transform", # 수정
     description    = "멀티 dag 2 transform",  # 수정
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

def multi_dag_2_transform():
    pass

# 4. dag 생성
multi_dag_2_transform()