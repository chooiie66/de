'''
- 조건 분기, Trigger rule
- task가 일직선으로 진행 => 조건에 따라 분기할 수 있다.
'''

# 1. 모듈
from datetime import timedelta
import pendulum
from airflow.sdk import dag,task, TriggerRule
# 실제로는 업무를 하지 않는 오퍼레이터. 시작,분기,합류,그래프 구조 등 표현 시 사용.
from airflow.providers.standard.operators.empty import EmptyOperator
# 2.wjsdurqustn
KST = pendulum.timezone("Asia/Seoul")
# 3. DAG 정의
    # 2-1. Task 정의
    # 2-2. TASL 생성
    # 2-3. TASK 의존성수행순서)

# 3. DAG 정의
@dag(
     dag_id         = "04_basic_branching", # 수정
     description    = "조건 분기, TriggerRule",  # 수정
     default_args   = {
        "owner"             : "ai-cp2-07",
        "depends_on_past"   : False,      
        "retries"           : 1,          
        "retry_delay"       : timedelta(minutes=1),
     },
     schedule       = "@once",
     start_date     = pendulum.datetime(2026, 12, 20, tz=KST),
     catchup        = False,
     tags           = ["branching", "trigger_rule","basic"] # 수정
)


def basic_branching():
    # 3-1. TASK 정의
    # jinja : flask|django|fastapi의 템플릿엔진, LLM프럼프트, {% 수행문 %}, {{ 값 }}
    @task.bash(task_id="jinja_used_task")

    def jinja_used():
        # 활성화 : DAG을 ON시키는 상황에서 자동 실행된 결과물 -> ds오차 있음
        # 트리거 실행 : ds는 실제 실행(수행)시간으로 반영
        # {{ <context의 특정값을 추출하기 위한 키> }} => 바로 출력됨
        return (
            "echo '기준일 {{ ds }}';"
            "echo 'TASK ID {{ ti.task_id }}'"
        )

    @task.bash(task_id="macro_used_task")
    def macro_used():
        return (
            "echo '일주일 전 날짜 {{ macros.ds_add( ds, -7) }}';"
            "echo '난수 {{ macros.random() }}'" # jinja 템플릿 + macros.함수 활용
        )

    # 3-2. TASK 생성
    t1 = jinja_used()
    t2 = macro_used() 
    #t3 = 

    # 3-3. TASK 의존성(수행순서)
    t1 >> t2 >> #t3
    pass

# 4. DAG 생성
basic_branching()