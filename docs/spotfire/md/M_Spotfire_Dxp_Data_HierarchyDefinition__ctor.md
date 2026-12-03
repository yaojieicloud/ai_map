# HierarchyDefinition Constructor

| HierarchyDefinition Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[HierarchyDefinition](T_Spotfire_Dxp_Data_HierarchyDefinition.md)class.

            Create a new hierarchy definition.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public HierarchyDefinition( HierarchyNestingMode nestingMode, IList<string> levelExpressions )
```

##### Parameters
nestingModeType:[Spotfire.Dxp.DataHierarchyNestingMode](T_Spotfire_Dxp_Data_HierarchyNestingMode.md)The nesting mode.levelExpressionsType:System.Collections.GenericIListStringThe expressions for the levels

            in the hierarchy. This is the same syntax as calculated columns, see the[ColumnExpression](T_Spotfire_Dxp_Data_Expressions_ColumnExpression.md)class for utility methods.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the column expressions are not valid. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[HierarchyDefinition Class](T_Spotfire_Dxp_Data_HierarchyDefinition.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)