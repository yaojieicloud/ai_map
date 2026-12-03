# HierarchyDefinition Constructor

| HierarchyDefinition Constructor | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[HierarchyDefinition](T_Spotfire_Dxp_Data_HierarchyDefinition.md)class.

            Create a new hierarchy definition.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[HierarchyDefinition Class](T_Spotfire_Dxp_Data_HierarchyDefinition.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)