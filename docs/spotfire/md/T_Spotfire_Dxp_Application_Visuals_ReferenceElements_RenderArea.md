# RenderArea Enumeration

| RenderArea Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Render areaNamespace:[Spotfire.Dxp.Application.Visuals.ReferenceElements](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(70, 0)] public enum RenderArea
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | InPanels | 0 | Render elements inside the visualization. No additional space is reserved for the elements. |
|   | OutsideNear | 1 | Render elements to the left/bottom of the visualization, depending on visualization and element orientation. |
|   | OutsideFar | 2 | Render elements to the right/top of the visualization, depending on visualization and element orientation. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.ReferenceElements Namespace](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)