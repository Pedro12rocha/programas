SELECT ativo,
       COUNT(*) AS turnos,
       SUM(parada) AS parada_min,
       ROUND(100.0 * SUM(previsto - parada) / SUM(previsto), 2) AS disponibilidade_pct,
       ROUND(60.0 * SUM(unidades) / NULLIF(SUM(previsto - parada), 0), 2) AS unidades_hora_operacao
FROM turnos
GROUP BY ativo
ORDER BY disponibilidade_pct, ativo;
