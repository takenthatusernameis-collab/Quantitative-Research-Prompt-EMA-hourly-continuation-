# EMA Hourly Continuation — LMWR/USDT P8_34

**Symbol:** LMWR/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 795 |
| net_profit_factor | 0.4265 |
| net_win_rate | 0.3836 |
| gross_profit_factor | 0.7977 |
| gross_win_rate | 0.4038 |
| sharpe_ratio | -11.8608 |
| sortino_ratio | -6.3843 |
| max_drawdown | 0.9876 |
| cagr | -0.9587 |
| net_avg_win | 24.0752 |
| net_avg_loss | -35.1343 |
| avg_hold_time_bars | 5.6151 |
| exposure | 0.3720 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
