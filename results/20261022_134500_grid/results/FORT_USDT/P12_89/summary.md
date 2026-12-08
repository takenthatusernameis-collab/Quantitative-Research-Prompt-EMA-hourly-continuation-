# EMA Hourly Continuation — FORT/USDT P12_89

**Symbol:** FORT/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 456 |
| net_profit_factor | 0.4794 |
| net_win_rate | 0.4145 |
| gross_profit_factor | 0.7568 |
| gross_win_rate | 0.4298 |
| sharpe_ratio | -6.2417 |
| sortino_ratio | -2.5259 |
| max_drawdown | 0.8124 |
| cagr | -0.6982 |
| net_avg_win | 39.4053 |
| net_avg_loss | -58.1852 |
| avg_hold_time_bars | 11.8947 |
| exposure | 0.4484 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
