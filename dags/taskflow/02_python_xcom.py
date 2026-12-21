'''
Python 작업(task), XCom을 통한 데이터 task 간 공유/전달, Context 이해
XCOM은 ti에 의해 작성(반환값) 될 수 있고, 다른 task에서 참조해 데이터를 획득할 수 있음. => task간 데이터 전달
이런 공간을 총관 관리하는 곳이 Context라고 함. Airflow는 task 실행에 대한 전체 관리 공간 Context 제공함.
'''

# 1. 모듈 가져오기
from datetime import timedelta
import pendulum
# get_current_context 함수는 task 실행 시 context 정보를 획득하는 함수.
from airflow.sdk import dag, task, get_current_context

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
        dag_id      = "02_python_xcom",         # 수정
        description = "python 수행, xcom 사용", # 수정
        default_args=default_args, 
        schedule    = "@daily",    
        start_date  = pendulum.datetime(2026,12,20, tz="Asia/Seoul"), 
        catchup     = False,         
        tags        = ["python", "xcom", "context"] # 수정
)
def basic_bash():
    # 2-1. TASK 정의 - taskflow 사용
    @task(task_id="extract_task")
    def _extract():
        return "추출한 데이터를 xcom에 게시"
    @task(task_id="trasnform_task")
    def _transform(data):
        print(f"transform :{data}")
    # 2-2. task 생성
    data = _extract()
    _transform(data)        # _extract() ti가 xcom에 게시된 내용을 _transform() ti에게 전달하겠다.
    
    pass

# 3. @dag가 연결된 함수를 호출 -> dag 객체 생성
bash_dag = basic_bash()
