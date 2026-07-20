# traky-reviewer-sandbox
Sandbox privado para probar Traky Reviewer

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Vivamus sodales dapibus vehicula. Fusce ut ex sagittis, viverra erat quis, volutpat lectus. Nunc quis ex mattis, ultrices purus in, pretium libero. Sed semper eleifend tortor, id hendrerit ex porta ac. Ut sagittis ultrices volutpat. Nullam nisl eros, hendrerit sit amet tincidunt vel, rhoncus in mauris. Curabitur convallis nibh ante, quis scelerisque turpis aliquam in. Sed efficitur et tortor placerat ultrices. Mauris lobortis purus ac lectus bibendum, eu suscipit est consectetur.

Pruebaaaaaaaaaaaaaaaaaaaa

```php
static::updating(function ($partner) {
    if ($partner->isDirty('status') && ! PartnerStatusService::isInsideTransition()) {
        throw new \LogicException('Partner status must be changed via PartnerStatusService::transition(), not by a direct save.');
    }
});

```

Only PartnerStatusService::transition() may touch status from now on. ADR 0001 spells it out explicitly, ties in matrix (partner_status_transitions), audit, requires_reason, optimistic lock.

