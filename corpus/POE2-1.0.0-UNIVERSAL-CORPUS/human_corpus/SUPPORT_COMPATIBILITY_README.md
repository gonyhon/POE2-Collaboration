# Support Compatibility

- pair rows: 60393
- distinct skills: 395
- distinct supports: 567

전체 pair를 Markdown으로 복제하지 않습니다.
SQLite `support_compatibility` 테이블을 사용합니다.

예:
```sql
SELECT support_name
FROM support_compatibility
WHERE skill_name = 'Permafrost Bolts'
ORDER BY support_name;
```
