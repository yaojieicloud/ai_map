# ColumnAdditionCollectionAdd Method (String, IDataFormatter)

| ColumnAdditionCollectionAdd Method (String, IDataFormatter) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a column computed from the expression.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ColumnAddition Add( string expression, IDataFormatter formatter )
```

##### Parameters
expressionType:SystemStringThe expression that defines the column.formatterType:[Spotfire.Dxp.Data.FormattersIDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)The formatter to use for the resulting column.
##### Return Value
Type:[ColumnAddition](T_Spotfire_Dxp_Data_Transformations_ColumnAddition.md)The newly created[ColumnAddition](T_Spotfire_Dxp_Data_Transformations_ColumnAddition.md).
## Remarks

---
If the expression contains an as-clause, then that will be used as the name of the

            column. Otherwise, the expression itself will be used as the name.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColumnAdditionCollection Class](T_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection.md)Add Overload[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)