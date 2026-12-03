# MiniatureVisualizationGetRenderTriggerCore Method

| MiniatureVisualizationGetRenderTriggerCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override to create and return a render trigger. 

            The render trigger is used to signal when the visualization is invalid and need to re-render.

            Note that it should not fire when highlight changes.

            The default implementation returns a[NeverTrigger](F_Spotfire_Dxp_Framework_DocumentModel_Trigger_NeverTrigger.md).Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected override Trigger GetRenderTriggerCore()
```

##### Return Value
Type:[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)The AppearanceTrigger.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[MiniatureVisualization Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_MiniatureVisualization.md)[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)