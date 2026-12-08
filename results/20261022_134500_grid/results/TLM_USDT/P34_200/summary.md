# EMA Hourly Continuation — TLM/USDT P34_200

**Symbol:** TLM/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 299 |
| net_profit_factor | 0.4635 |
| net_win_rate | 0.3880 |
| gross_profit_factor | 0.6789 |
| gross_win_rate | 0.4013 |
| sharpe_ratio | -5.5652 |
| sortino_ratio | -1.8099 |
| max_drawdown | 0.7089 |
| cagr | -0.5826 |
| net_avg_win | 52.1995 |
| net_avg_loss | -71.3843 |
| avg_hold_time_bars | 16.7826 |
| exposure | 0.4147 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
