# EMA Hourly Continuation — SUPRA/USDT P26_89

**Symbol:** SUPRA/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 524 |
| net_profit_factor | 0.5543 |
| net_win_rate | 0.4370 |
| gross_profit_factor | 0.7704 |
| gross_win_rate | 0.4370 |
| sharpe_ratio | -5.7797 |
| sortino_ratio | -2.5225 |
| max_drawdown | 0.8151 |
| cagr | -0.6982 |
| net_avg_win | 43.7803 |
| net_avg_loss | -61.3143 |
| avg_hold_time_bars | 5.8130 |
| exposure | 0.2538 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
