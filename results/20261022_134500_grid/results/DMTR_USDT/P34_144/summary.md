# EMA Hourly Continuation — DMTR/USDT P34_144

**Symbol:** DMTR/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 248 |
| net_profit_factor | 0.6242 |
| net_win_rate | 0.4798 |
| gross_profit_factor | 0.9000 |
| gross_win_rate | 0.4798 |
| sharpe_ratio | -3.0149 |
| sortino_ratio | -0.9031 |
| max_drawdown | 0.4837 |
| cagr | -0.3523 |
| net_avg_win | 62.5772 |
| net_avg_loss | -92.4864 |
| avg_hold_time_bars | 14.4234 |
| exposure | 0.2981 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
