# Douyin and Qianchuan

Use for Douyin content, Qianchuan advertising, livestreaming, product cards, creator traffic, and ecommerce conversion analysis.

## Optional Market Data Enhancement

For current product, creator, shop, brand, livestream, video/material, or category market signals, read `references/integrations/cmm-api-external-skill.md`. Treat its external data as a third-party market signal, not as Douyin official, Qianchuan account, order-system, or financial truth.

- Keep user-supplied Qianchuan/store data separate from third-party interval data; do not silently mix them in calculations.
- Use external data to screen, preserve provider ordering, compare official indices, generate hypotheses, and add market context. Do not create exact ranks from interval midpoints; do not force a winner when values share an interval and no comparable index exists.
- Use precise account/store/order data for ROI, profitability, refund, budget, and scale decisions.
- Label outputs as `数据验证版` only when the external query actually succeeds; otherwise use `定性版` and mark gaps as `待补数据`.

## Metric Reading
- ROI = GMV / spend when both are provided.
- CTR indicates click intent, not purchase quality.
- CVR and成交成本 indicate conversion quality.
- CPM/CPC/CPE show traffic cost and engagement cost.
- GMV without margin/refund cannot prove profitability.

## Analysis Layers
1. Account or campaign level: spend, GMV, ROI, stability.
2. Material level: exposure, CTR, CVR, ROI, cost per order, fatigue.
3. Audience level: broad interest vs purchase intent.
4. Livestream/store承接: enter-room, stay, interaction, product click, add-to-cart, order.
5. Product mechanism: price, coupon, set, gift, inventory, hero SKU.

## Common Judgments
- High CTR, weak conversion: hook is strong but audience or purchase reason may be weak.
- Average CTR, stable conversion: content may be narrower but better matched to buyers.
- ROI stable but scale limited: need similar素材 replication and audience expansion tests.
- Conversion fluctuates: check budget changes, learning phase,素材 fatigue, livestream schedule, product-page changes.

## Recommended Actions
- Split素材 into引流素材, 成交素材, 放量素材.
- Do not scale budget based only on CTR.
- Build素材-level xlsx table before deciding放量.
- Compare high-click and high-conversion素材 to form a hybrid test.
