# EMA Hourly Continuation — VERONA/USDT P26_89

**Symbol:** VERONA/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 316 |
| net_profit_factor | 0.3839 |
| net_win_rate | 0.3766 |
| gross_profit_factor | 0.6065 |
| gross_win_rate | 0.3797 |
| sharpe_ratio | -6.7248 |
| sortino_ratio | -2.2708 |
| max_drawdown | 0.7872 |
| cagr | -0.6698 |
| net_avg_win | 40.8841 |
| net_avg_loss | -64.3292 |
| avg_hold_time_bars | 10.8924 |
| exposure | 0.2868 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
