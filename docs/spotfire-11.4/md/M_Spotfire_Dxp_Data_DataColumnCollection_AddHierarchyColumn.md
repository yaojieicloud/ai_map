# DataColumnCollectionAddHierarchyColumn Method

| DataColumnCollectionAddHierarchyColumn Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Add a new hierarchy column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)