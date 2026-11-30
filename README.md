# gmall Data Platform (Huawei Cloud training project)

Team e-commerce analytics project (gmall). Hive data warehouse results are exported to MySQL with DataX, simple models run on the MySQL tables, and a FastAPI + Vue dashboard shows the result.

I did the **big data** (`bigdata/`) and **AI** (`ai/`) part myself. The software part (`software/`) was built by my teammates, it is included so the whole project can run.

| Folder | Task |
|---|---|
| `bigdata/datax/` | DataX jobs, HDFS (Hive ADS / DIM / DWD tables) -> MySQL `gmall`. |
| `bigdata/gen_mysql_create_table.py` | Reads each ADS table schema from Hive (`DESCRIBE`), maps `string` to `varchar(255)`, and writes the MySQL `CREATE TABLE` into the job `preSql`. |
| `bigdata/mysql_ads_tables.sql` | MySQL DDL of all exported tables. |
| `ai/naive_bayes/` | Predicts missing user gender with a hand-written naive Bayes. `tm1_tm2.py` / `ca1_ca2.py` build each user's top 2 brand / category in last 30 days as features, `NaiveBays.py` trains and predicts. |
| `ai/retention/` | Linear regression by gradient descent (NumPy) predicting user retention rate from order amount and order count (`regresive.py`), `upload.py` writes prediction back to `user_liucun`. |
| `ai/mindnlp/` | Work on [mindnlp](https://github.com/mindspore-lab/mindnlp): `uie.py` runs UIE review sentiment extraction, `acc_test.py` checks MindSpore LLaMA output against HuggingFace PyTorch, `information_extraction.patch` fixes classification result joining in `UIEWork`. Run these inside a mindnlp checkout. |
| `software/backend/` | FastAPI server (team). `api/` routes, `op/` MySQL queries turned into ECharts dataset format. |
| `software/frontend/` | Vue 3 + Element Plus + ECharts dashboard (team): channel flow, user change, trade, path sankey, rankings, coupon / activity, user portrait. |

## Run

Database login is read from env var, not stored in code:

```bash
export GMALL_DB_HOST=... GMALL_DB_PORT=3306 GMALL_DB_USER=root GMALL_DB_PASSWORD=...
```

DataX jobs use `${mysql_host}`, `${mysql_password}` and `${exportdir}`:

```bash
python datax.py -p"-Dmysql_host=... -Dmysql_password=... -Dexportdir=/warehouse/gmall/ads/ads_user_stats" gmall.ads_user_stats.json
```

Dashboard:

```bash
cd software/backend && pip install fastapi uvicorn pymysql && python main.py   # port 8080
cd software/frontend && npm install && npm run serve   # set VUE_APP_API_BASE in .env.local if backend is not on localhost:8080
```
