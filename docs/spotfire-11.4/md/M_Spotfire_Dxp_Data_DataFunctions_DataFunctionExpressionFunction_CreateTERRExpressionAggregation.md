# DataFunctionExpressionFunctionCreateTERRExpressionAggregation Method

| DataFunctionExpressionFunctionCreateTERRExpressionAggregation Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates an aggregating expression function that will be executed using TERR when used in an expression.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionExpressionFunction Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionExpressionFunction.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)