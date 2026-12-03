# ColumnNameMatch Enumeration

| ColumnNameMatch Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Describes which axis of a visualization to extract the column names from and treat like a
            pseudo column that is matched against a column in a secondary table.Namespace:[Spotfire.Dxp.Application.Visuals.ReferenceElements](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(68, 0)] public enum ColumnNameMatch
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | ValueAxis | 0 | Column names are extracted from the value axis expression. The value axis is determined by the orientation of a reference element: Y for horizontal and X for vertical. |
|   | YAxis | 1 | One column name is extracted from the Y axis expression. |
|   | XAxis | 2 | One column name is extracted from the X axis expression. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.ReferenceElements Namespace](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)