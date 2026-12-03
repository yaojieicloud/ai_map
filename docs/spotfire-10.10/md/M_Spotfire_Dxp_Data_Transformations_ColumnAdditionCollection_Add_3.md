# ColumnAdditionCollectionAdd Method (String, String, IDataFormatter)

| ColumnAdditionCollectionAdd Method (String, String, IDataFormatter) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a column computed from the expression.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColumnAdditionCollection Class](T_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection.md)Add Overload[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)