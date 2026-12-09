# EMA Hourly Continuation — GHX/USDT P144_200

**Symbol:** GHX/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 267 |
| net_profit_factor | 0.2164 |
| net_win_rate | 0.3371 |
| gross_profit_factor | 0.4647 |
| gross_win_rate | 0.3596 |
| sharpe_ratio | -8.4198 |
| sortino_ratio | -2.6545 |
| max_drawdown | 0.8479 |
| cagr | -0.7423 |
| net_avg_win | 25.8930 |
| net_avg_loss | -60.8460 |
| avg_hold_time_bars | 4.7154 |
| exposure | 0.1049 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
