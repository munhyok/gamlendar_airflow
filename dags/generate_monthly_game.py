from __future__ import annotations
import pendulum
import datetime
from airflow.sdk import dag, task
from airflow.providers.standard.operators.python import PythonOperator
from airflow.providers.google.cloud.operators.vertex_ai.generative_model import (
    GenerativeModelGenerateContentOperator,
    GenerativeModelHook
    )
from scripts.python.generate_monthly_game.csv_dataframe import read_csv_to_dataframe
from scripts.python.generate_monthly_game.game_update import game_update
import pandas as pd
import os

from dotenv import load_dotenv

load_dotenv()

GCP_PROJECT_ID = os.getenv("PROJECT_ID")
GCP_REGION = os.getenv("REGION")
GCP_CONN_ID = os.getenv("GCP_CONN_ID")
CURRENT_MONTH = datetime.datetime.now().strftime("%-m월")

@dag(
    #schedule='0 0 15 * *', # 매월 15일 00시 00분에 실행
    start_date=pendulum.datetime(2023, 1, 1, tz="UTC"),
    catchup=False,
    tags=["Monthly"],
    template_searchpath=["/opt/airflow/scripts/shell"],
    
)

def generate_monthly_game():
    
    @task.bash
    def run_gemini_bash():
        return "generate_monthly_game.sh"

    #아니 이거 무슨 2번 돌렸다고 99원이 들었네....
    #@task
    #def generate_content():
    #    
    #    hook = GenerativeModelHook()
    #    
    #    response = hook.generative_model_generate_content(
    #        contents = [f"{CURRENT_MONTH}에 출시하는 신작게임과 주목할만한 게임을 찾아주는데 플랫폼은 steam,playstation,xbox,nintendo switch 까지고 title(eng), title(kor), releaseDate column으로 정리하고 csv 형식으로만 출력해(다른 설명없이 데이터만)"],
    #        project_id = GCP_PROJECT_ID,
    #        location = GCP_REGION,
    #        pretrained_model = "gemini-2.5-pro",
    #        
    #    )
    #    
    #    return response


    @task
    def load_csv(response):
        csv = read_csv_to_dataframe(response)
        return csv
    
    @task
    def update_game(csv):
        game_update(csv)
    
    
    # 순차적으로 실행하기 위해선 인수를 넣어야한다.
    #run_bash = run_gemini_bash()
    response = run_gemini_bash()
    csv = load_csv(response)
    update_game(csv)
    
generate_monthly_game()