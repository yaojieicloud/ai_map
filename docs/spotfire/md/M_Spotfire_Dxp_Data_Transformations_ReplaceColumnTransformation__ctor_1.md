# ReplaceColumnTransformation Constructor (DataColumnSignature, String, String, IDataFormatter)

| ReplaceColumnTransformation Constructor (DataColumnSignature, String, String, IDataFormatter) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[ReplaceColumnTransformation](T_Spotfire_Dxp_Data_Transformations_ReplaceColumnTransformation.md)class.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ReplaceColumnTransformation( DataColumnSignature columnToReplace, string resultColumnName, string expression, IDataFormatter formatter )
```

##### Parameters
columnToReplaceType:[Spotfire.Dxp.DataDataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)The column to replace.resultColumnNameType:SystemStringThe name of the resulting column. Can benullor empty, in which case the original column name is kept.expressionType:SystemStringThe expression to use.formatterType:[Spotfire.Dxp.Data.FormattersIDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)The formatter to use.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ReplaceColumnTransformation Class](T_Spotfire_Dxp_Data_Transformations_ReplaceColumnTransformation.md)ReplaceColumnTransformation Overload[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)