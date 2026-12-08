# EMA Hourly Continuation — VERONA/USDT P8_144

**Symbol:** VERONA/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 310 |
| net_profit_factor | 0.4877 |
| net_win_rate | 0.3968 |
| gross_profit_factor | 0.6877 |
| gross_win_rate | 0.4032 |
| sharpe_ratio | -5.3225 |
| sortino_ratio | -1.7676 |
| max_drawdown | 0.6928 |
| cagr | -0.5746 |
| net_avg_win | 53.3943 |
| net_avg_loss | -72.0102 |
| avg_hold_time_bars | 24.9452 |
| exposure | 0.6444 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
