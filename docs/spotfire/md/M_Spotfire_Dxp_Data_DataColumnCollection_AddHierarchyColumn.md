# DataColumnCollectionAddHierarchyColumn Method

| DataColumnCollectionAddHierarchyColumn Method | Spotfire 15.1 API Reference |
| --- | --- |
Add a new hierarchy column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataColumn AddHierarchyColumn( string name, HierarchyDefinition hierarchyDefinition )
```

##### Parameters
nameType:SystemStringThe name of the hierarchy.hierarchyDefinitionType:[Spotfire.Dxp.DataHierarchyDefinition](T_Spotfire_Dxp_Data_HierarchyDefinition.md)The hierarchy definition.
##### Return Value
Type:[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The newly created hierarchy column.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the name of the column is not valid or already exists in the collection. |
| [ExpressionException](T_Spotfire_Dxp_Data_Exceptions_ExpressionException.md) | Thrown if the definition is not valid. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)