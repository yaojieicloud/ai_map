# DetailsDisplayMode Enumeration

| DetailsDisplayMode Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
This enumeration specifies whether the details (tooltips) display the name of the columns/expressions
            they are based upon, or the property in the plot they represent.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)