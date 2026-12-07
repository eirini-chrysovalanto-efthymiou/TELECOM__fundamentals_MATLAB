CREATE TABLE measurements (
    sample_id TEXT PRIMARY KEY NOT NULL,
    timestamp TEXT NOT NULL,
    location TEXT NOT NULL CHECK(length(location) BETWEEN 1 AND 100),
    band_ghz REAL NOT NULL CHECK(band_ghz IN (2.4, 5, 6)),
    signal_dbm REAL NOT NULL CHECK(signal_dbm BETWEEN -130 AND 0),
    latency_ms REAL NOT NULL CHECK(latency_ms >= 0),
    download_mbps REAL NOT NULL CHECK(download_mbps >= 0),
    packet_loss_pct REAL NOT NULL CHECK(packet_loss_pct BETWEEN 0 AND 100)
);
CREATE INDEX measurements_location_band ON measurements(location, band_ghz);
