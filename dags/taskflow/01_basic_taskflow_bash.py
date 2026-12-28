'''
airflow 3.x task flow 중심
'''
# 1. 모듈 가져오기
from datetime import timedelta
import pendulum
# 3.x 기준 dag, task를 sdk를 통해서 획득(경로)
from airflow.sdk import dag, task

# 2번에서 위로 올라옴. 2번 보고 와서 확인할 것.
# 필요 시 외부에서 구성하는 변수값들
default_args = {
    "owner"             : "ai-cp2-07",  # 소유주 메타정보
    "depends_on_past"   : False ,       # 이번 Dag의 실행이 이전 Dag의 실행 성공을 대기하도록 강제 X
    "retries"           : 1,            # Task 실패 시 최초 시도 이외에 최대 1회 재시도 허용
    "retry_delay"       : timedelta(minutes=5), # 실패 후 재시도는 5분 후에 진행
}


# 2. dag 정의
@dag(
        dag_id      = "01_basic_taskflow_bash", # 고유한 값(dag들 간에)
        description = "task flow 기반 구성", # dag 설명
        default_args=default_args, 
        schedule    = "@daily",    
        start_date  = pendulum.datetime(2026,12,20, tz="Asia/Seoul"), 
        catchup     = False,         
        tags        = ["bash","basic","operator"] #DAG 검색하기 위한 태그
)
def basic_bash():
    # 2-1. TASK 정의 - taskflow 사용
    # 2-1-1. 시간 출력 task 
    
    @task.bash(task_id="date_print")
    def date_print():        # bask operator 구성, taks 정의됨
        return "date"
    
    # 2-1-2. 5초간 잠시 대기 task
    @task.bash(task_id="sleep")                 # 리턴값이 bash 커맨드가 되고, 종류별로 상이함
    def sleep():
        return "sleep 5"
    
    # 2-1-3. 메시지 출력 task
    @task.bash(task_id="echo_print")
    def echo_print():
        return 'echo "hello airflow task"'
    
    # 2-2. task 생성
    t1 = date_print()
    t2 = sleep()
    t3 = echo_print()
    
    # 2-3. 의존성 부여, task 실행 순서 정의 
    t1 >> t2 >> t3
    pass

# 3. @dag가 연결된 함수를 호출 -> dag 객체 생성
bash_dag = basic_bash()
