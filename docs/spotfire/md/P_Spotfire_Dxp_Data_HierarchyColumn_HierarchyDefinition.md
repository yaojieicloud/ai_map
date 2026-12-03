# HierarchyColumnHierarchyDefinition Property

| HierarchyColumnHierarchyDefinition Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the definition for the hierarchy column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public HierarchyDefinition HierarchyDefinition { get; set; }
```

##### Property Value
Type:[HierarchyDefinition](T_Spotfire_Dxp_Data_HierarchyDefinition.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the column is not a hierarchy column anymore. |
| [ExpressionException](T_Spotfire_Dxp_Data_Exceptions_ExpressionException.md) | Thrown if the hierarchy definition was not valid. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[HierarchyColumn Class](T_Spotfire_Dxp_Data_HierarchyColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)