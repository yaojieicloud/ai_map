# DetailsDisplayMode Enumeration

| DetailsDisplayMode Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
This enumeration specifies whether the details (tooltips) display the name of the columns/expressions
            they are based upon, or the property in the plot they represent.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[PersistenceVersionAttribute(2, 0)] public enum DetailsDisplayMode
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | PropertyNames | 0 | Displays the plot property names, for instance "X" or "Y". |
|   | ColumnNames | 1 | Displays the underlying column name or expression, for instance "SUM(Sales)". |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)