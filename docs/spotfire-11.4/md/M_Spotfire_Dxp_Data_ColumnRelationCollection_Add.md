# ColumnRelationCollectionAdd Method

| ColumnRelationCollectionAdd Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds the specified relation to the collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Add( ColumnRelation relation )
```

##### Parameters
relationType:[Spotfire.Dxp.DataColumnRelation](T_Spotfire_Dxp_Data_ColumnRelation.md)The relation.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [ExpressionTypeException](T_Spotfire_Dxp_Data_Exceptions_ExpressionTypeException.md) | Thrown if the relation did not pass type checking. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColumnRelationCollection Class](T_Spotfire_Dxp_Data_ColumnRelationCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)