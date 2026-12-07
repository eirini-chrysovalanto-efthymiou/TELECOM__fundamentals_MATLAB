-- Illustrative alert thresholds, not an industry certification or diagnosis.
-- A sample is flagged once even when more than one condition is true.
WITH classified AS (
    SELECT *, CASE WHEN signal_dbm < -75 OR latency_ms > 80
                       OR packet_loss_pct > 2 THEN 1 ELSE 0 END AS flagged
    FROM measurements
)
SELECT location, band_ghz, COUNT(*) AS samples,
       AVG(signal_dbm) AS avg_signal_dbm,
       AVG(latency_ms) AS avg_latency_ms,
       AVG(download_mbps) AS avg_download_mbps,
       AVG(packet_loss_pct) AS avg_loss_pct,
       SUM(flagged) AS flagged_samples,
       100.0 * SUM(flagged) / COUNT(*) AS flagged_pct,
       MIN(timestamp) AS first_sample, MAX(timestamp) AS last_sample
FROM classified
GROUP BY location, band_ghz
ORDER BY avg_download_mbps DESC, location, band_ghz;
