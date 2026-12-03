# DataFunctionExpressionFunctionCreateTERRExpressionAggregation Method

| DataFunctionExpressionFunctionCreateTERRExpressionAggregation Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates an aggregating expression function that will be executed using TERR when used in an expression.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static DataFunctionExpressionFunction CreateTERRExpressionAggregation( string script, string name, string description, string section, DataType returnType )
```

##### Parameters
scriptType:SystemStringThe script.nameType:SystemStringThe name of the method.descriptionType:SystemStringThe description.sectionType:SystemStringThe method section.returnTypeType:[Spotfire.Dxp.DataDataType](T_Spotfire_Dxp_Data_DataType.md)The data type of the column returned from the TERR script.
##### Return Value
Type:[DataFunctionExpressionFunction](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunction.md)The data function expression function.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunctionExpressionFunction Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunction.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)