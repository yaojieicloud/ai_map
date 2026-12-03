# DataRelationCollectionAdd Method

| DataRelationCollectionAdd Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a relation to this collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DataRelation Add( DataTable leftTable, DataTable rightTable, string relationExpression )
```

##### Parameters
leftTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The left table.rightTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The right table.relationExpressionType:SystemStringThe relation expression.
##### Return Value
Type:[DataRelation](T_Spotfire_Dxp_Data_DataRelation.md)The new data relation.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the relation is not valid. |

## Remarks

---
If the expression is F=H and one of the subexpressions, say H, has return type string while the other do not

            this operation will rewrite the expression so H is casted to F:s datatype. This differs from how other expressions

            work in dxp as string is not normally implicitly casted to other datatypes but is needed for API-compatibility here.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataRelationCollection Class](T_Spotfire_Dxp_Data_DataRelationCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)