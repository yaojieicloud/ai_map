# DataColumnCollectionAddHierarchyColumn Method

| DataColumnCollectionAddHierarchyColumn Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Add a new hierarchy column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)