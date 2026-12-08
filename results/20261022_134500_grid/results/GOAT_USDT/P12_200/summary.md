# EMA Hourly Continuation — GOAT/USDT P12_200

**Symbol:** GOAT/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 190 |
| net_profit_factor | 0.7121 |
| net_win_rate | 0.4842 |
| gross_profit_factor | 1.0076 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -1.9933 |
| sortino_ratio | -0.5223 |
| max_drawdown | 0.3689 |
| cagr | -0.2190 |
| net_avg_win | 77.7539 |
| net_avg_loss | -102.4999 |
| avg_hold_time_bars | 48.6211 |
| exposure | 0.7635 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
