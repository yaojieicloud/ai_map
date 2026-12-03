# ModDataViewVisualizationGetRenderTriggerCore Method

| ModDataViewVisualizationGetRenderTriggerCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override to create and return a render trigger. 

            The render trigger is used to signal when the visualization is invalid and need to re-render.

            Note that it should not fire when highlight changes.

            The default implementation returns a[NeverTrigger](F_Spotfire_Dxp_Framework_DocumentModel_Trigger_NeverTrigger.md).Namespace:[Spotfire.Dxp.Application.Mods](N_Spotfire_Dxp_Application_Mods.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7
## See Also

---

##### Reference
[ModDataViewVisualization Class](T_Spotfire_Dxp_Application_Mods_ModDataViewVisualization.md)[Spotfire.Dxp.Application.Mods Namespace](N_Spotfire_Dxp_Application_Mods.md)[VisualContentGetRenderTrigger](M_Spotfire_Dxp_Application_Visuals_VisualContent_GetRenderTrigger.md)