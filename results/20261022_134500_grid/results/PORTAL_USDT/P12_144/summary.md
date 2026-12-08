# EMA Hourly Continuation — PORTAL/USDT P12_144

**Symbol:** PORTAL/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 348 |
| net_profit_factor | 0.5931 |
| net_win_rate | 0.4540 |
| gross_profit_factor | 0.8237 |
| gross_win_rate | 0.4540 |
| sharpe_ratio | -3.9660 |
| sortino_ratio | -1.4148 |
| max_drawdown | 0.6193 |
| cagr | -0.4850 |
| net_avg_win | 55.0725 |
| net_avg_loss | -77.2202 |
| avg_hold_time_bars | 22.7529 |
| exposure | 0.6598 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
