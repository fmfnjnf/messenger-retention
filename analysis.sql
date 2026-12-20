WITH users AS (
 SELECT s.uid,cast(s.day/7 AS integer)+1 AS cohort,
 max(m.day=s.day+1) AS d1,max(m.day=s.day+7) AS d7,
 max(m.day=s.day+14) AS d14
 FROM retention s LEFT JOIN retention m ON m.uid=s.uid AND m.event='send'
 WHERE s.event='signup' GROUP BY s.uid,s.day
)
SELECT cohort,count(*) AS n,round(100.0*sum(coalesce(d1,0))/count(*),1) AS d1_pct,
 round(100.0*sum(coalesce(d7,0))/count(*),1) AS d7_pct,
 round(100.0*sum(coalesce(d14,0))/count(*),1) AS d14_pct
FROM users GROUP BY cohort ORDER BY cohort;
