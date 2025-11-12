#!bin/bash
export GEMINI_API_KEY="{{ conn.GEMINI_API_KEY.password }}"

current_month=$(date +%m)
echo "Current month: $current_month"

gemini "${current_month}월에 출시하는 신작게임과 주목할만한 게임을 찾아주는데 플랫폼은 steam,playstation,xbox,nintendo switch 까지고 title(eng), title(kor), releaseDate column으로 정리하고 csv 형식으로만 출력해(다른 설명없이 데이터만)" --model gemini-2.5-pro > /opt/airflow/data/output.csv