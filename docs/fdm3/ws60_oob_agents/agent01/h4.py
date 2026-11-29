"""agent01 sitting 3: the idea 54 family as a function of the trigger line and the agreeing lines."""
import h, h2, h3
def two_part(d, trig, others, rule='xback', orule=None, oob_trig=None):
    w = d['ws60r']
    oob = []
    for L in (oob_trig or [trig]):
        oob += [(t, k) for t, k in h.allext(d, L, rule) if (k == 'over77' and w[t] < 23) or (k == 'under23' and w[t] > 77)]
    return oob + h3.opp_last(d, h2.conf(d, trig, others, rule=rule, orule=orule))
