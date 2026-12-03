# ColumnReplacementCollectionAdd Method (String, String, ColumnSelection, IDataFormatter)

| ColumnReplacementCollectionAdd Method (String, String, ColumnSelection, IDataFormatter) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Replace the columns in selection with one created from expression.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public ColumnReplacement Add( string nameExpression, string expression, ColumnSelection selection, IDataFormatter formatter )
```

##### Parameters
nameExpressionType:SystemStringThe name of the column.expressionType:SystemStringThe expression used to compute the column.selectionType:[Spotfire.Dxp.Data.TransformationsColumnSelection](T_Spotfire_Dxp_Data_Transformations_ColumnSelection.md)The columns to replace.formatterType:[Spotfire.Dxp.Data.FormattersIDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)The formatter to use for the resulting column.
##### Return Value
Type:[ColumnReplacement](T_Spotfire_Dxp_Data_Transformations_ColumnReplacement.md)
## Remarks

---
Use[ColumnNameSymbol](P_Spotfire_Dxp_Data_Transformations_ExpressionTransformation_ColumnNameSymbol.md)in the name or expression if you wish to refer to the current 

            column inselection. Ifselectioncontains 

            more than one column the resulting names will be uniquified.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColumnReplacementCollection Class](T_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection.md)Add Overload[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)