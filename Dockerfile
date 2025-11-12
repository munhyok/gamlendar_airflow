ARG AIRFLOW_VERSION=3.1.0
FROM apache/airflow:${AIRFLOW_VERSION}

# Node.js 설치 (Gemini CLI가 Node.js 기반이므로)
USER root
ARG NODE_MAJOR=20
RUN apt-get update \
    && apt-get install -y --no-install-recommends curl \
    && curl -fsSL https://deb.nodesource.com/setup_${NODE_MAJOR}.x | bash - \
    && apt-get install -y nodejs \
    && rm -rf /var/lib/apt/lists/*

# gemini-cli 전역 설치
RUN npm install -g @google/gemini-cli


# Airflow 사용자 권한으로 복귀
USER airflow

RUN pip install pandas
RUN pip install pymongo

