# DetailsDisplayMode Enumeration

| DetailsDisplayMode Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This enumeration specifies whether the details (tooltips) display the name of the columns/expressions
            they are based upon, or the property in the plot they represent.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)