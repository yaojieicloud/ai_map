# BarSegmentHandling Enumeration

| BarSegmentHandling Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
An enum used to specify how reference elements are rendered on a[BarChart](T_Spotfire_Dxp_Application_Visuals_BarChart.md)or[CombinationChart](T_Spotfire_Dxp_Application_Visuals_CombinationChart.md)for different values of[StackMode](P_Spotfire_Dxp_Application_Visuals_BarChart_StackMode.md).Namespace:[Spotfire.Dxp.Application.Visuals.ReferenceElements](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(68, 0)] public enum BarSegmentHandling
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | None | 0 | Render reference elements in the middle of each category. |
|   | AdaptToSideBySide | 1 | Render reference elements on the corresponding bar segment in each category when side-by-side bars ([None](T_Spotfire_Dxp_Application_Visuals_StackMode.md)) is used. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.ReferenceElements Namespace](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)