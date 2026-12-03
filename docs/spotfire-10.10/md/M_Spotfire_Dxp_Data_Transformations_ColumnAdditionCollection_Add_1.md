# ColumnAdditionCollectionAdd Method (String, IDataFormatter)

| ColumnAdditionCollectionAdd Method (String, IDataFormatter) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a column computed from the expression.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColumnAdditionCollection Class](T_Spotfire_Dxp_Data_Transformations_ColumnAdditionCollection.md)Add Overload[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)