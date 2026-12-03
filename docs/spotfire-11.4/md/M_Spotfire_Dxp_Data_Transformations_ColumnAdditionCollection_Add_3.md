# ColumnAdditionCollectionAdd Method (String, String, IDataFormatter)

| ColumnAdditionCollectionAdd Method (String, String, IDataFormatter) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a column computed from the expression.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public ColumnAddition Add( string columnNameExpression, string expression, IDataFormatter formatter )
```

##### Parameters
columnNameExpressionType:SystemStringThe name of the resulting column.expressionType:SystemStringThe expression used to compute the column.formatterType:[Spotfire.Dxp.Data.FormattersIDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)The formatter used by the resulting column.
##### Return Value
Type:[ColumnAddition](T_Spotfire_Dxp_Data_Transformations_ColumnAddition.md)The newly created[ColumnAddition](T_Spotfire_Dxp_Data_Transformations_ColumnAddition.md).
## Remarks

---
If the expression also contains an as-clause, this will be ignored in favor ofcolumnNameExpression.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColumnAdditionCollection Class](T_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection.md)Add Overload[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)