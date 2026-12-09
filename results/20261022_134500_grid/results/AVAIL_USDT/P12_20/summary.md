# EMA Hourly Continuation — AVAIL/USDT P12_20

**Symbol:** AVAIL/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 757 |
| net_profit_factor | 0.1357 |
| net_win_rate | 0.3038 |
| gross_profit_factor | 0.5916 |
| gross_win_rate | 0.3659 |
| sharpe_ratio | -18.0949 |
| sortino_ratio | -10.0301 |
| max_drawdown | 0.9994 |
| cagr | -0.9954 |
| net_avg_win | 6.8216 |
| net_avg_loss | -21.9407 |
| avg_hold_time_bars | 3.2880 |
| exposure | 0.2074 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
