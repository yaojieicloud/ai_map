# HierarchyColumnHierarchyDefinition Property

| HierarchyColumnHierarchyDefinition Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the definition for the hierarchy column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[HierarchyColumn Class](T_Spotfire_Dxp_Data_HierarchyColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)