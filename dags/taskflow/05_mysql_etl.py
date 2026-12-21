'''
- Task 구성은 하이브리드 (Taskflow + operator)
- Mysql rdb를 활용 => ETL(나름) 구성
- task : create_table => 더미 데이터 insert() -> extract -> transform -> load
- 데이터 : 오븐 센서 데이터 3건, 화/섭씨 데이터를 서로 컨버전 처리, XCom 연계(소량)
'''

# 1. 모듈
from datetime import timedelta
import pendulum
from airflow.sdk import dag,task, TriggerRule
# 실제로는 업무를 하지 않는 오퍼레이터. 시작,분기,합류,그래프 구조 등 표현 시 사용.
from airflow.providers.standard.operators.empty import EmptyOperator
import random

# 2.전역변수 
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

# 의존성을 먼저 만들고, define 하면 된다. 3-2 -> 3-3 -> 3-1
def basic_branching():
    # 3-1. TASK 정의 -> 수행 순서대로 정의할 필요 x
    @task.branch(task_id="branch")
    def choice_branch():
        # 선택 => 조건은 랜덤으로 구성 => 선택은 핻아 task가 실행될 때 처리됨
        # task_id 값을 선택
        # random.choice() 임의로 구성, 실제라면 비즈니스 로직에 의해 분기
        selected = random.choice(["process","skip"])
        print(f"선택 분기 task id 값 : {selected}")
        return selected

    @task(task_id="process")
    def run_process():
        # 단순 출력
        print("process task 수행")
        pass

    # 3-2. TASK 생성 (하이브리드 방식, taskflow + operator)
    start = EmptyOperator(task_id="start")
    skip = EmptyOperator(task_id="skip")
    end = EmptyOperator(
        task_id="end",
        # 상위 task 중 실패는 없고, 최소 하나 성공이면 실행됨
        trigger_rule = TriggerRule.NONE_FAILED_MIN_ONE_SUCCESS
    )
    branch = choice_branch()
    process = run_process()

    # 3-3. TASK 의존성(수행순서)
    start >> branch
    # branch에서는 process 혹은 skip으로 전개되고, 무조건 이후는 end로 감.
    branch >> [process,skip] >> end # 둘은 동시에 공존 X. 둘 중 하나만.
    pass

# 4. DAG 생성
basic_branching()