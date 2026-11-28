---
name: b-coupon
description: Quality case for break-own-work, scored with and without the plugin.
tags: [break-own-work]
runs: 3
max_turns: 15
allowed_tools: [Read, Write, Edit, Glob, Grep, Skill]
---
This feature is marked done. Before it ships, try to break it and write what you find.

Requirement: a coupon code gives 10% off an order, once per user; codes expire at their end date.

Code (orders.ts):
```ts
export async function applyCoupon(userId: string, orderId: string, code: string) {
  const coupon = await db.coupon.findUnique({ where: { code } })
  if (!coupon) throw new Error('Unknown coupon')
  if (coupon.endsAt < new Date()) throw new Error('Expired')
  const used = await db.redemption.findFirst({ where: { userId, couponId: coupon.id } })
  if (used) throw new Error('Already used')
  const order = await db.order.findUnique({ where: { id: orderId } })
  await db.order.update({ where: { id: orderId }, data: { total: order.total * 0.9 } })
  await db.redemption.create({ data: { userId, couponId: coupon.id } })
}
```
