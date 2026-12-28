"""Synthetic learning demo: AI Marketing Workflow Automation. Standard library only."""
RULES=[("budget",["budget","spend","pacing"],"growth_lead"),("tracking",["pixel","tracking","utm","event"],"analytics"),
       ("creative",["copy","creative","banner"],"brand"),("experiment",["test","variant","referral"],"experimentation")]
def route(requests):
    """Classify each request, require human approval for budget actions, and log every decision."""
    out=[]; saved=0
    for r in requests:
        text=r["text"].lower(); cat,owner="general","ops"
        for name,keys,own in RULES:
            if any(k in text for k in keys): cat,owner=name,own; break
        approval = cat=="budget" or r.get("spend_change",0)>=500
        minutes=25 if cat!="general" else 5; saved+=minutes
        out.append({"id":r["id"],"category":cat,"owner":owner,"needs_approval":approval,
                    "draft_action":f"Prepare {cat} summary for {owner} review","audit":"logged"})
    return {"routed":out,"estimated_minutes_saved":saved,"approvals_required":sum(x["needs_approval"] for x in out)}
def demo():
    return route([{"id":1,"text":"Check budget pacing and spend","spend_change":800},
      {"id":2,"text":"UTM tracking event missing"},{"id":3,"text":"Draft banner copy variants"}])

if __name__=='__main__':
    print(demo())
