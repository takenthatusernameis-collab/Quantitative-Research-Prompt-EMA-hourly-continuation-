# EMA Hourly Continuation — KRL/USDT P26_89

**Symbol:** KRL/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 203 |
| net_profit_factor | 0.2174 |
| net_win_rate | 0.3596 |
| gross_profit_factor | 0.8107 |
| gross_win_rate | 0.4433 |
| sharpe_ratio | -7.9836 |
| sortino_ratio | -2.2477 |
| max_drawdown | 0.8120 |
| cagr | -0.7031 |
| net_avg_win | 30.8457 |
| net_avg_loss | -79.6641 |
| avg_hold_time_bars | 18.8571 |
| exposure | 0.3190 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
