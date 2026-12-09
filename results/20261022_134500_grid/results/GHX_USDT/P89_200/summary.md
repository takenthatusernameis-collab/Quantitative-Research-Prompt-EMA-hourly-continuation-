# EMA Hourly Continuation — GHX/USDT P89_200

**Symbol:** GHX/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 260 |
| net_profit_factor | 0.2680 |
| net_win_rate | 0.3423 |
| gross_profit_factor | 0.5008 |
| gross_win_rate | 0.3654 |
| sharpe_ratio | -7.2604 |
| sortino_ratio | -2.2334 |
| max_drawdown | 0.7812 |
| cagr | -0.6676 |
| net_avg_win | 32.0317 |
| net_avg_loss | -62.2174 |
| avg_hold_time_bars | 10.8038 |
| exposure | 0.2341 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
