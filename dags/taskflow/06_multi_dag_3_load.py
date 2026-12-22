# 1. 모듈
from datetime import timedelta
import pendulum
from airflow.sdk import dag,task, get_current_context
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from common.sensor import CREATE_SENSOR_TABLE, load_csv

# 2.전역변수 (옵션)
KST = pendulum.timezone("Asia/Seoul") # 한국 표준 시


# 3. DAG 정의
@dag(
     dag_id         = "06_multi_dag_3_load", # 수정
     description    = "멀티 Dag 3 load",  # 수정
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

def multi_dag_3_load():
    # 3-1. SQLExecuteQueryOperator를 이용해 테이블 생성 (없다면)
    create_table = SQLExecuteQueryOperator(
        task_id = "create_table_task",
        conn_id = "mysql_default",
        sql =  CREATE_SENSOR_TABLE
    )
    # 3-2. load 처리 (csv 로부터 데이터를 획득하여 처리)
    @task(task_id= "load")
    def load():
        # csv_path 획득
        contxt = get_current_context()
        cas_path = context[
        create_table = SQLExecuteQueryOperator9
        task_id = "create_table_task",
        conn_id = "mysql_default",
        sql = "CRREATE_SENSOR_TABLE"0
        ]
        # 저장
        load_Csv(csv_path)

    create_table >> load()

# 4. dag 생성
multi_dag_3_load()