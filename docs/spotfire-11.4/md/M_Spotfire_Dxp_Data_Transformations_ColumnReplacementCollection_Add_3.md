# ColumnReplacementCollectionAdd Method (String, String, ColumnSelection, IDataFormatter)

| ColumnReplacementCollectionAdd Method (String, String, ColumnSelection, IDataFormatter) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Replace the columns in selection with one created from expression.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColumnReplacementCollection Class](T_Spotfire_Dxp_Data_Transformations_ColumnReplacementCollection.md)Add Overload[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)