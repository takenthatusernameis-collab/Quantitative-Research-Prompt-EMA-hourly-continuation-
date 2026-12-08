# EMA Hourly Continuation — COOKIE/USDT P21_34

**Symbol:** COOKIE/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 593 |
| net_profit_factor | 0.3751 |
| net_win_rate | 0.4030 |
| gross_profit_factor | 0.8031 |
| gross_win_rate | 0.4418 |
| sharpe_ratio | -10.0470 |
| sortino_ratio | -4.6944 |
| max_drawdown | 0.9597 |
| cagr | -0.9020 |
| net_avg_win | 24.0742 |
| net_avg_loss | -43.3295 |
| avg_hold_time_bars | 3.0641 |
| exposure | 0.1514 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
