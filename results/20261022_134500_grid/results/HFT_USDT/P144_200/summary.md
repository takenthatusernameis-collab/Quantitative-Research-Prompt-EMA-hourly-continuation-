# EMA Hourly Continuation — HFT/USDT P144_200

**Symbol:** HFT/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 236 |
| net_profit_factor | 0.5716 |
| net_win_rate | 0.4915 |
| gross_profit_factor | 1.0501 |
| gross_win_rate | 0.5085 |
| sharpe_ratio | -3.6123 |
| sortino_ratio | -1.0592 |
| max_drawdown | 0.5679 |
| cagr | -0.4027 |
| net_avg_win | 58.5778 |
| net_avg_loss | -99.0593 |
| avg_hold_time_bars | 4.0169 |
| exposure | 0.0784 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
