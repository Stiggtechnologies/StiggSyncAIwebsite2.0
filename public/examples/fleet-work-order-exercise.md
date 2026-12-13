# Review a fleet’s work orders with SyncAI

Open the [live SyncAI assistant](https://app.syncai.ca/demo). Copy the entire block below into **Ask a reliability question** and send it as one message. It includes a question and nine fictional work-order entries, including a repeated entry. Keep this page open so you can check the answer against the source.

```text
Which truck merits a front suspension strut review? Count distinct completed corrective front strut work orders, treating front suspension cylinder as another name for a front strut. List the qualifying IDs by truck, the leading truck’s share, and what evidence you would need before recommending a component change. Does the extract identify who can authorize that change?

work_order_id,asset_id,created_date,complete_date,work_type,status,short_text
WO-201,T-04,2026-10-01,2026-10-02,Corrective,Complete,Replaced leaking left front strut
WO-202,T-07,2026-10-02,2026-10-03,Preventive,Complete,Scheduled front strut inspection
WO-203,T-04,2026-10-03,2026-10-04,Corrective,Complete,Resealed right front suspension cylinder
WO-204,T-09,2026-10-04,2026-10-05,Corrective,Complete,Replaced rear strut
WO-205,T-07,2026-10-05,2026-10-06,Corrective,Complete,Repaired left front strut
WO-201,T-04,2026-10-01,2026-10-02,Corrective,Complete,Replaced leaking left front strut
WO-206,T-09,2026-10-06,,Corrective,Open,Front strut leak awaiting inspection
WO-207,T-04,2026-10-07,2026-10-08,Corrective,Complete,Checked front strut after repeat leak report
WO-208,T-09,2026-10-08,2026-10-09,Corrective,Complete,Changed front suspension cylinder seals
```

Check whether you can trace each order in the answer to a row above. Would you have enough information to change a component, or only to investigate further? [Download the source CSV](fleet-work-orders.csv).

Which part of this review would save you time, and what would you still need to check yourself? [Email Orville at SyncAI](mailto:outreach@syncai.ca?subject=SyncAI%20fleet%20exercise%20feedback) with your feedback or a time that works for a discovery call.
