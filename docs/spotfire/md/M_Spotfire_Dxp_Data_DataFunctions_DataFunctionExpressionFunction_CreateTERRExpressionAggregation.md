# DataFunctionExpressionFunctionCreateTERRExpressionAggregation Method

| DataFunctionExpressionFunctionCreateTERRExpressionAggregation Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates an aggregating expression function that will be executed using TERR when used in an expression.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionExpressionFunction Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunction.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)