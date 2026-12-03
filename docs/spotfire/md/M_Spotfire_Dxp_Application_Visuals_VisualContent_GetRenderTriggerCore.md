# VisualContentGetRenderTriggerCore Method

| VisualContentGetRenderTriggerCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override to create and return a render trigger. 

            The render trigger is used to signal when the visualization is invalid and need to re-render.

            Note that it should not fire when highlight changes.

            The default implementation returns a[NeverTrigger](F_Spotfire_Dxp_Framework_DocumentModel_Trigger_NeverTrigger.md).Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual Trigger GetRenderTriggerCore()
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
[VisualContent Class](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)[VisualContentGetRenderTrigger](M_Spotfire_Dxp_Application_Visuals_VisualContent_GetRenderTrigger.md)