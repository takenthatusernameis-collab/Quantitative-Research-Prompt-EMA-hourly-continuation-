# EMA Hourly Continuation — SUPRA/USDT P20_34

**Symbol:** SUPRA/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 739 |
| net_profit_factor | 0.4540 |
| net_win_rate | 0.3748 |
| gross_profit_factor | 0.7904 |
| gross_win_rate | 0.3843 |
| sharpe_ratio | -11.8993 |
| sortino_ratio | -6.1920 |
| max_drawdown | 0.9863 |
| cagr | -0.9546 |
| net_avg_win | 29.5794 |
| net_avg_loss | -39.0665 |
| avg_hold_time_bars | 2.3099 |
| exposure | 0.1422 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
