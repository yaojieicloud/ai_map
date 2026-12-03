# LinkValueRendererSettingsGetRenderTriggerCore Method

| LinkValueRendererSettingsGetRenderTriggerCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override to create and return a render trigger.

            The render trigger is used to signal when the settings have changed so that

            re-rendering is neccessary.

            The default implementation returns a[NeverTrigger](F_Spotfire_Dxp_Framework_DocumentModel_Trigger_NeverTrigger.md).Namespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LinkValueRendererSettings Class](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_LinkValueRendererSettings.md)[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)