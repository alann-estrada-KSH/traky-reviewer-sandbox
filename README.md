# traky-reviewer-sandbox
Sandbox privado para probar Traky Reviewer

```php
static::updating(function ($partner) {
    if ($partner->isDirty('status') && ! PartnerStatusService::isInsideTransition()) {
        throw new \LogicException('Partner status must be changed via PartnerStatusService::transition(), not by a direct save.');
    }
});

```

Only PartnerStatusService::transition() may touch status from now on. ADR 0001 spells it out explicitly, ties in matrix (partner_status_transitions), audit, requires_reason, optimistic lock.

El CLI oficial admite OAuth interactivo y remoto, pero los términos actuales de Antigravity prohíben utilizar software o servicios de terceros para acceder al servicio mediante Antigravity OAuth. Por ello puede instalarse y probarse interactivamente, pero su driver automático debe permanecer deshabilitado hasta obtener confirmación contractual de Google o usar un método empresarial/API autorizado para automatización.

Los wrappers de bin/ constituyen la única adaptación específica de cada CLI. Antes de habilitar un proveedor:

Fijar e instalar una versión concreta del CLI en el Dockerfile.
Confirmar sus flags headless y read-only para esa versión.
Confirmar que imprime exclusivamente el JSON de templates/output-schema.json.
Configurar credenciales de organización/API; no copiar sesiones personales al contenedor.
Probar rate limits reales y ajustar sus patrones/cooldown.
En local INSTALL_PROVIDER_CLIS=true. Antes de producción conviene descargar y verificar los instaladores, fijar versiones cuando el proveedor lo permita y conservar un hash de la imagen validada.
