# LinkValueRendererSettingsGetRenderTriggerCore Method

| LinkValueRendererSettingsGetRenderTriggerCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override to create and return a render trigger.

            The render trigger is used to signal when the settings have changed so that

            re-rendering is neccessary.

            The default implementation returns a[NeverTrigger](F_Spotfire_Dxp_Framework_DocumentModel_Trigger_NeverTrigger.md).Namespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected override Trigger GetRenderTriggerCore()
```

##### Return Value
Type:[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[LinkValueRendererSettings Class](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_LinkValueRendererSettings.md)[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)