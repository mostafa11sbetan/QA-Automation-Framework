# Test plan

Scope: public practice applications only. No real purchases, production credentials or customer data are used.

| ID | Area | Scenario | Expected |
| --- | --- | --- | --- |
| UI-01 | Login | Valid user | Inventory displayed |
| UI-02 | Login | Wrong password | Error |
| UI-03 | Login | Locked user | Error |
| UI-04 | Login | Missing username | Required field error |
| UI-05 | Login | Missing password | Required field error |
| UI-06 | Inventory | Display products | Nonempty product list |
| UI-07 | Inventory | Sort Z to A | Names descending |
| UI-08 | Inventory | Sort low to high | Prices ascending |
| UI-09 | Cart | Add backpack | Correct product and quantity |
| UI-10 | Cart | Remove backpack | Empty cart |
| UI-11 | Checkout | Complete order | Confirmation page |
| UI-12 | Checkout | Missing first name | Required field error |
| UI-13 | Checkout | Missing last name | Required field error |
| UI-14 | Checkout | Missing postal code | Required field error |
| API-01 | API | Get existing post | 200, expected fields |
| API-02 | API | Filter posts | 200, matching user IDs |
| API-03 | API | Simulated creation | 201, echoed data |
| API-04 | API | Unknown post | 404 |

Execution: Chromium and Python requests. External service availability can affect results. A passing demo suite does not certify a production application.
