"""Расчёт юнит-экономики и бюджетных моделей для учебника (моделирование)."""
AED = 3.6725

def uae_unit(price_aed=69.0, ref=0.15, fba=9.5, storage=0.21, landed_usd=3.13, ads_pct=0.10, ret_pct=0.02, vat_on_fees=True):
    v = 1.05 if vat_on_fees else 1.0
    r = dict(price=price_aed, referral=price_aed*ref*v, fba=fba*v, storage=storage*v,
             landed=landed_usd*AED, ads=price_aed*ads_pct, returns=price_aed*ret_pct)
    r['profit'] = r['price'] - sum(r[k] for k in ['referral','fba','storage','landed','ads','returns'])
    r['margin'] = r['profit']/price_aed
    r['roi'] = r['profit']/r['landed']
    return r

def us_unit(price=24.99, ref=0.15, fba=4.60, surcharge=0.035, storage=0.13, placement=0.0, landed=3.79, ads_pct=0.12, ret_pct=0.03):
    r = dict(price=price, referral=price*ref, fba=fba*(1+surcharge), storage=storage, placement=placement,
             landed=landed, ads=price*ads_pct, returns=price*ret_pct)
    r['profit'] = price - sum(r[k] for k in ['referral','fba','storage','placement','landed','ads','returns'])
    r['margin'] = r['profit']/price
    r['roi'] = r['profit']/landed
    return r

if __name__ == '__main__':
    for a in [0.10, 0.20]:
        u = uae_unit(ads_pct=a); print('UAE ads', a, {k: round(v, 2) for k, v in u.items()})
    for a in [0.12, 0.25]:
        u = us_unit(ads_pct=a); print('US ads', a, {k: round(v, 2) for k, v in u.items()})
    # break-even ACoS = profit before ads / price
    u = uae_unit(ads_pct=0); print('UAE BE ACoS', round(u['profit']/u['price'], 3))
    u = us_unit(ads_pct=0); print('US BE ACoS', round(u['profit']/u['price'], 3))
