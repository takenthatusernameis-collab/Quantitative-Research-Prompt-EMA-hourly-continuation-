# EMA Hourly Continuation — XAVA/USDT P100_200

**Symbol:** XAVA/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 136 |
| net_profit_factor | 0.5172 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 1.0162 |
| gross_win_rate | 0.5074 |
| sharpe_ratio | -2.9732 |
| sortino_ratio | -0.6567 |
| max_drawdown | 0.4061 |
| cagr | -0.2828 |
| net_avg_win | 57.6193 |
| net_avg_loss | -111.4001 |
| avg_hold_time_bars | 18.2941 |
| exposure | 0.2073 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
