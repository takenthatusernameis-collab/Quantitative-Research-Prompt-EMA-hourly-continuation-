# EMA Hourly Continuation — BANANA/USDT P21_89

**Symbol:** BANANA/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 394 |
| net_profit_factor | 0.6263 |
| net_win_rate | 0.4822 |
| gross_profit_factor | 1.0143 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -4.1503 |
| sortino_ratio | -1.5617 |
| max_drawdown | 0.6761 |
| cagr | -0.5286 |
| net_avg_win | 56.9761 |
| net_avg_loss | -84.7324 |
| avg_hold_time_bars | 11.9695 |
| exposure | 0.3898 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
