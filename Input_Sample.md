# Sample Inputs & Outputs

Reference samples for testing both ML modules in the AI Invoice Intelligence Portal.

---

## Module 1 — Invoice Manual Approval Prediction

### Sample 1: Auto-Approve (No Flag)

**Input**

| Field | Value |
|-------|------:|
| Invoice Quantity | `100` |
| Invoice Amount (USD) | `18500` |
| Freight Cost (USD) | `250` |
| Total Item Quantity (PO) | `100` |
| Total Item Amount (USD) | `18500` |

**Output**

| Field | Value |
|-------|------:|
| Prediction | Auto-Approve (No Flag) |
| Confidence Score | 54.27% |
| P(No Flag) | 54.27% |
| P(Flag) | 45.73% |
| Message | Invoice appears consistent and can proceed without flagging. |

---

### Sample 2: Flag for Manual Approval

**Input**

| Field | Value |
|-------|------:|
| Invoice Quantity | `100` |
| Invoice Amount (USD) | `50000` |
| Freight Cost (USD) | `250` |
| Total Item Quantity (PO) | `100` |
| Total Item Amount (USD) | `10000` |

**Output**

| Field | Value |
|-------|------:|
| Prediction | Flag for Manual Approval |
| Confidence Score | 59.33% |
| P(No Flag) | 40.67% |
| P(Flag) | 59.33% |
| Message | Invoice is recommended for manual review. |

---

## Module 2 — Freight Cost Prediction

### Sample Input

| Field | Value |
|-------|------:|
| Invoice Amount / Dollars | `18500` |

### Sample Output

| Field | Value |
|-------|------:|
| Estimated Freight Cost | $97.79 |
| Currency | USD |
| Message | Freight cost estimated successfully from invoice amount. |

---

## How to Test

1. Run the app: `python app.py`
2. Open http://127.0.0.1:5000
3. Open each prediction module
4. Enter the sample values above
5. Compare results with this file
