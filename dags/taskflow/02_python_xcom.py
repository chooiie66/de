'''
Python 작업(task), XCom을 통한 데이터 task 간 공유/전달, Context 이해
XCOM은 ti에 의해 작성(반환값) 될 수 있고, 다른 task에서 참조해 데이터를 획득할 수 있음. => task간 데이터 전달
이런 공간을 총관 관리하는 곳이 Context라고 함. Airflow는 task 실행에 대한 전체 관리 공간 Context 제공함.
- ds, ds_nodash를 통해서 ti의 실행 날짜 정보를 획득 할 수 있다.
- run_id등에는 시분초 정보도 들어있다. 단 tz 조정 필요함.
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
        # Context 조회
        context = get_current_context() # ti의 내부 정보, 메타정보 접근 가능
        # 내부 정보 접근
        ti = context["ti"]  # 현재 task instance 참조값 획득
        run_id = context["run_id"] # DAG Run의 고유 식별 문자열
        # 논리적 날짜 조회 or 시작 날짜 
        base_date = context.get("logical_date") or context["dag_run"].start_date # 논리적 날짜 조회 or 시작날짜 조회
        # ds => YYYY-MM-DD 형식     ds를 기본으로 씀.
        ds    = context.get("ds") or base_date.strftime("%Y-%m-%d")
        # ds_nodash : 구분자 제거
        ds_nodash = context.get("ds_nodash") or base_date.strtfime("%Y%m%d")
        # kst 시간대로 base_date 값 출력
        KST         = pendulum.timezone("Asia/Seoul")
        kst         = pendulum.instance(base_date).in_timezone(KST)

        # @task로 정의된 함수에서 반환 -> xcom 공간(스토리지)에 기록됨
        return f"ds={ds}    ds_nodash={ds_nodash}   run_id={run_id}"
    
    @task(task_id="trasnform_task")
    def _transform(data):
        # xcom의 게시된 정보는 특정 ti의 반환값을 직접 넣거나, 참조하여 획득한다.
        # log => print
        print(f"transform :{data}")

    # 2-2. task 생성
    data = _extract()
    _transform(data)        # _extract() ti가 xcom에 게시된 내용을 _transform() ti에게 전달하겠다.
    
    pass

# 3. @dag가 연결된 함수를 호출 -> dag 객체 생성
bash_dag = basic_bash()
