from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator

# 1. CRITICAL: Hardcoded Data Warehouse & Cloud Secrets (Triggers Secret Scanning)
SNOWFLAKE_ACCOUNT = "prod_finance.us-east-1"
SNOWFLAKE_USER = "AIRFLOW_PROD_ADMIN"
SNOWFLAKE_PASSWORD = "ProdSnowflakeMasterPassword@2026!"
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"


def export_customer_pii(**context):
    # 2. CRITICAL: Arbitrary Code Execution via eval() on DAG run configuration
    conf = context["dag_run"].conf or {}
    transform_rule = conf.get("transform_expr", "1 + 1")
    return eval(transform_rule)


with DAG(
    dag_id="prod_etl_customer_export",
    start_date=datetime(2026, 1, 1),
    schedule_interval="@daily",
    catchup=False,
) as dag:

    run_transform = PythonOperator(
        task_id="transform_records",
        python_callable=export_customer_pii,
    )

    # 3. CRITICAL: Remote Code Execution (RCE) via Unescaped Jinja DAG Conf in BashOperator
    sync_to_bucket = BashOperator(
        task_id="sync_s3_export",
        bash_command="aws s3 cp /tmp/export.csv s3://prod-pii-dump/{{ dag_run.conf['target_path'] }}",
    )

    run_transform >> sync_to_bucket
