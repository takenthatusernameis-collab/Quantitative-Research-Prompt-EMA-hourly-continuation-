# EMA Hourly Continuation — NATIX/USDT P12_200

**Symbol:** NATIX/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 103 |
| net_profit_factor | 0.8240 |
| net_win_rate | 0.5049 |
| gross_profit_factor | 1.0390 |
| gross_win_rate | 0.5146 |
| sharpe_ratio | -0.7922 |
| sortino_ratio | -0.1543 |
| max_drawdown | 0.1594 |
| cagr | -0.0700 |
| net_avg_win | 85.2199 |
| net_avg_loss | -105.4444 |
| avg_hold_time_bars | 95.9417 |
| exposure | 0.8235 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
