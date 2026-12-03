# AddCalculatedColumnTransformation Constructor (String, String, IDataFormatter)

| AddCalculatedColumnTransformation Constructor (String, String, IDataFormatter) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[AddCalculatedColumnTransformation](T_Spotfire_Dxp_Data_Transformations_AddCalculatedColumnTransformation.md)class.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public AddCalculatedColumnTransformation( string resultColumnName, string expression, IDataFormatter formatter )
```

##### Parameters
resultColumnNameType:SystemStringThe name of the column to add. Can benullor empty, in which case the expression is used as name.expressionType:SystemStringThe expression that defines the column.formatterType:[Spotfire.Dxp.Data.FormattersIDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)The formatter to set.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddCalculatedColumnTransformation Class](T_Spotfire_Dxp_Data_Transformations_AddCalculatedColumnTransformation.md)AddCalculatedColumnTransformation Overload[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)