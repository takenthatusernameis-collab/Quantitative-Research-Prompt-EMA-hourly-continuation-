# EMA Hourly Continuation — HMSTR/USDT P12_34

**Symbol:** HMSTR/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 761 |
| net_profit_factor | 0.3659 |
| net_win_rate | 0.4034 |
| gross_profit_factor | 0.7402 |
| gross_win_rate | 0.4179 |
| sharpe_ratio | -11.7275 |
| sortino_ratio | -6.1808 |
| max_drawdown | 0.9872 |
| cagr | -0.9570 |
| net_avg_win | 18.5451 |
| net_avg_loss | -34.2710 |
| avg_hold_time_bars | 3.9172 |
| exposure | 0.2484 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
