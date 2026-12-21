'''
- Jinja 템플릿 활용, macro 사용, cointext 활용
'''

# 1. 모듈
from datetime import timedelta
import pendulum
from airflow.sdk import dag,task,get_current_context

# 2.wjsdurqustn
KST = pendulum.timezone()
# 3. DAG 정의
    # 2-1. Task 정의
    # 2-2. TASL 생성
    # 2-3. TASK 의존성수행순서)

# 3. DAG 정의
@dag(
     dag_id         = "03_context_jinja_macro", # 수정
     description    = "context,jinja,macro 사용",  # 수정
     default_args   = {
        "owner"             : "ai-cp2-15",
        "depends_on_past"   : False,      
        "retries"           : 1,          
        "retry_delay"       : timedelta(minutes=1),
     },
     schedule       = "@once",
     start_date     = pendulum.datetime(2026, 12, 20, tz=KST),
     catchup        = False,
     tags           = ["jinja", "macro", "context"] # 수정
)

def basic_context_jinja_mraro():
    # 3-1. TASK 정의
    # jinja : flask|django|fastapi의 템플릿 엔진, LLM의 prompt
    #task.bash(task_id="jinja_used_track")
    def jinja-used():
        # context의 특정값을 추출하기 위한 키값 그대로 사용
        # 활성화 : DAG을 ON 시키는 상황에서 자동 실행된 결과물 > ds 오차 있음
        # 트리거 실행 : ds는 실제 숳애(쑤행)시간으로 변경
        # {{ context의 특정값을 추출하기 위한 키 -> }} -> 바로 출력함.
        return(
            "echo 기준일 {{ ds }}';"
            "echo 'TASK ID { ti.task_id}}'"
        )

    @task.bash(task_id="macro_used_task")
    def macro_used():
        return (
            "echo '일주일 전 날짜 {{macro.ds_add(ds,-7)}}';"
            "echo '난수 {{macros.random()}} '" # jinja 템플릿 + macros.함수활용
        ) 
    # 3-2 TASK 생성
    t1 = jinja_used()
    t2= jinja_macro()
    t3= 
# DAG 생성 