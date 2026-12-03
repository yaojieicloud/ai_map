# ReplaceColumnTransformation Constructor (DataColumnSignature, String, String, IDataFormatter)

| ReplaceColumnTransformation Constructor (DataColumnSignature, String, String, IDataFormatter) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[ReplaceColumnTransformation](T_Spotfire_Dxp_Data_Transformations_ReplaceColumnTransformation.md)class.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ReplaceColumnTransformation Class](T_Spotfire_Dxp_Data_Transformations_ReplaceColumnTransformation.md)ReplaceColumnTransformation Overload[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)