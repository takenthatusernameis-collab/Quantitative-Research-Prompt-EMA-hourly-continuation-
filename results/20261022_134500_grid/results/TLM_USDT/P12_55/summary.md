# EMA Hourly Continuation — TLM/USDT P12_55

**Symbol:** TLM/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 579 |
| net_profit_factor | 0.4715 |
| net_win_rate | 0.4231 |
| gross_profit_factor | 0.8232 |
| gross_win_rate | 0.4560 |
| sharpe_ratio | -7.5298 |
| sortino_ratio | -3.4457 |
| max_drawdown | 0.9067 |
| cagr | -0.8091 |
| net_avg_win | 32.7146 |
| net_avg_loss | -50.8964 |
| avg_hold_time_bars | 7.4801 |
| exposure | 0.3580 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
